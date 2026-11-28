// mCASTING — visite guidée : une carte flottante et un halo sur la zone expliquée, le reste de la fenêtre assombri et flouté.
// Elle ne modifie rien : elle affiche l'écran Casting pendant la visite et rétablit l'écran de départ à la fin.
// Premier lancement (une fois, jamais en version de dev), puis menu Aide ▸ Visite guidée et Réglages.
import SwiftUI

/// Zones repérées par la visite (attachées aux vues avec `.tourAnchor(_:)`).
enum TourSpot: String { case projects, characters, strip, filters, voice, clones, lines, deliver, status }

struct TourAnchorKey: PreferenceKey {
    static let defaultValue: [String: Anchor<CGRect>] = [:]
    static func reduce(value: inout [String: Anchor<CGRect>], nextValue: () -> [String: Anchor<CGRect>]) { value.merge(nextValue()) { a, _ in a } }
}
extension View {
    func tourAnchor(_ s: TourSpot?) -> some View { anchorPreference(key: TourAnchorKey.self, value: .bounds) { a in s.map { [$0.rawValue: a] } ?? [:] } }
}

@MainActor final class Tour: ObservableObject {
    static let shared = Tour()
    static let seenKey = "tour.seen"
    /// Étapes : zone éclairée (nil = carte au centre) ; les textes sont les clés tour.<n>.k / .t / .p.
    static let spots: [TourSpot?] = [nil, .projects, .characters, .strip, .filters, .voice, .clones, .lines, .deliver, .status]
    @Published var active = false
    @Published var step = 0
    private var previous: Screen = .casting

    func start() {
        let s = AppState.shared
        previous = s.screen
        s.screen = .casting; s.castTab = 0
        step = 0; active = true
    }
    func next() { if step < Self.spots.count - 1 { step += 1 } else { finish() } }
    func back() { if step > 0 { step -= 1 } }
    func go(_ i: Int) { step = max(0, min(Self.spots.count - 1, i)) }
    func finish() {
        active = false
        UserDefaults.standard.set(true, forKey: Self.seenKey)
        AppState.shared.screen = previous
    }
    /// Premier lancement : une seule fois, 1 s après la fenêtre, jamais en version de dev ni en essai silencieux ;
    /// si l'assistant de départ est ouvert, attend qu'il soit fermé.
    func startIfFirstLaunch() {
        let dev = (Bundle.main.bundleIdentifier ?? "").hasSuffix(".dev")
        guard !UserDefaults.standard.bool(forKey: Self.seenKey), !dev, !CommandLine.arguments.contains("--silent") else { return }
        waitThenStart(after: 3)      // la fenêtre apparaît à t = 2 s (splash)
    }
    private func waitThenStart(after delay: Double) {
        DispatchQueue.main.asyncAfter(deadline: .now() + delay) { [weak self] in
            guard let self, !self.active else { return }
            if SetupModel.shared.open { self.waitThenStart(after: 2) } else { self.start() }
        }
    }
}

/// Couche de la visite, posée sur toute l'interface principale.
struct TourOverlay: View {
    @ObservedObject var tour = Tour.shared
    let anchors: [String: Anchor<CGRect>]
    @State private var cardSize = CGSize(width: 340, height: 180)
    @FocusState private var focused: Bool
    private let cardW: CGFloat = 340, gap: CGFloat = 16, pad: CGFloat = 4

    var body: some View {
        GeometryReader { g in
            let spot = Tour.spots[tour.step]
            let target: CGRect? = spot.flatMap { anchors[$0.rawValue] }.map { g[$0] }
                .map { $0.insetBy(dx: -pad, dy: -pad).intersection(CGRect(origin: .zero, size: g.size).insetBy(dx: 4, dy: 4)) }
                .flatMap { $0.isNull || $0.isEmpty ? nil : $0 }
            let hole = target ?? CGRect(x: g.size.width / 2, y: g.size.height / 2, width: 0, height: 0)
            let place = placement(hole: target, in: g.size)
            ZStack(alignment: .topLeading) {
                // Seuls le voile et le halo glissent d'une zone à l'autre ; la carte change d'un coup (un fondu superposait l'ancienne).
                ZStack(alignment: .topLeading) {
                    veil(hole, g.size)
                    if let t = target {
                        RoundedRectangle(cornerRadius: 10, style: .continuous).strokeBorder(Flat.brand, lineWidth: 2)
                            .frame(width: t.width, height: t.height).offset(x: t.minX, y: t.minY).allowsHitTesting(false)
                    }
                }.animation(.easeOut(duration: 0.25), value: tour.step)
                card(place.side, arrowAt: place.arrow)
                    .frame(width: cardW)
                    .onGeometryChange(for: CGSize.self) { $0.size } action: { cardSize = $0 }
                    .offset(x: place.origin.x, y: place.origin.y)
                    .transaction { $0.animation = nil }
            }
        }
        .focusable().focused($focused).focusEffectDisabled()
        .onAppear { focused = true }
        .onKeyPress(.rightArrow) { tour.next(); return .handled }
        .onKeyPress(.leftArrow) { tour.back(); return .handled }
        .onKeyPress(.escape) { tour.finish(); return .handled }
    }

    /// Voile en quatre panneaux autour de la zone : il assombrit le reste et bloque les clics hors de la carte.
    func veil(_ h: CGRect, _ size: CGSize) -> some View {
        let parts = [CGRect(x: 0, y: 0, width: size.width, height: h.minY),
                     CGRect(x: 0, y: h.maxY, width: size.width, height: size.height - h.maxY),
                     CGRect(x: 0, y: h.minY, width: h.minX, height: h.height),
                     CGRect(x: h.maxX, y: h.minY, width: size.width - h.maxX, height: h.height)]
        return ZStack(alignment: .topLeading) {
            ForEach(0..<4, id: \.self) { i in
                let r = parts[i]
                Rectangle().fill(Color.black.opacity(0.66))     // pas de matériau flouté : il devient opaque quand la fenêtre est inactive
                    .frame(width: max(0, r.width), height: max(0, r.height)).offset(x: r.minX, y: r.minY)
            }
        }.contentShape(Rectangle()).onTapGesture {}       // un clic à côté ne déclenche rien dessous
    }

    enum Side { case none, left, right, top, bottom }
    /// Carte à droite de la zone (sinon à gauche, sinon dessous ou dessus), centrée sur elle, jamais hors de la fenêtre.
    func placement(hole: CGRect?, in size: CGSize) -> (origin: CGPoint, side: Side, arrow: CGFloat) {
        let ch = cardSize.height
        guard let h = hole else { return (CGPoint(x: (size.width - cardW) / 2, y: (size.height - ch) / 2), .none, 0) }
        var side = Side.left, x = h.maxX + gap, y = h.midY - ch / 2
        if x + cardW > size.width - 10 { x = h.minX - cardW - gap; side = .right }
        if x < 10 {
            side = .top; x = min(max(10, h.midX - cardW / 2), size.width - cardW - 10); y = h.maxY + gap
            if y + ch > size.height - 10 { y = h.minY - ch - gap; side = .bottom }
        }
        let top: CGFloat = h.minY < 48 ? 10 : 58      // sous la barre du haut (52 px), sauf si la zone y est
        y = min(max(top, y), size.height - ch - 10)
        let arrow = (side == .left || side == .right) ? min(max(16, h.midY - y), ch - 16) : min(max(16, h.midX - x), cardW - 16)
        return (CGPoint(x: x, y: y), side, arrow)
    }

    func card(_ side: Side, arrowAt a: CGFloat) -> some View {
        let n = tour.step + 1, count = Tour.spots.count
        let last = tour.step == count - 1
        return VStack(alignment: .leading, spacing: 6) {
            Text(L.t("tour.step", n, count) + " · " + L.t("tour.\(n).k")).font(.system(size: 10.5, weight: .bold)).tracking(0.5).foregroundStyle(Flat.brand).textCase(.uppercase)
            Text(L.t("tour.\(n).t")).font(.system(size: 15, weight: .semibold)).foregroundStyle(Flat.text).fixedSize(horizontal: false, vertical: true)
            Text(Self.rich(L.t("tour.\(n).p"))).font(.system(size: 12.5)).foregroundStyle(Flat.text2).lineSpacing(2).fixedSize(horizontal: false, vertical: true)
            // Points de progression sur leur propre ligne, boutons en dessous : rien ne dépasse, quelle que soit la langue.
            HStack(spacing: 5) {
                ForEach(0..<count, id: \.self) { i in
                    Capsule().fill(i == tour.step ? Flat.brand : Flat.ctl).frame(width: i == tour.step ? 16 : 6, height: 6)
                        .contentShape(Rectangle().inset(by: -4)).onTapGesture { tour.go(i) }
                }
            }.padding(.top, 8)
            HStack(spacing: 6) {
                if !last { Button(L.t("tour.skip")) { tour.finish() }.buttonStyle(.plain).foregroundStyle(Flat.text3).font(.system(size: 12)) }
                Spacer(minLength: 0)
                if tour.step > 0 { Button(L.t("tour.prev")) { tour.back() }.buttonStyle(FlatButton(small: true)) }
                Button(last ? L.t("tour.done") : L.t("tour.next")) { tour.next() }.buttonStyle(FlatButton(primary: true, small: true)).keyboardShortcut(.defaultAction)
            }.padding(.top, 4)
        }
        .padding(16)
        .background(RoundedRectangle(cornerRadius: 14, style: .continuous).fill(Flat.card))
        .overlay(RoundedRectangle(cornerRadius: 14, style: .continuous).strokeBorder(Flat.line, lineWidth: 1))
        .overlay(alignment: .topLeading) { arrow(side, at: a) }
        .shadow(color: .black.opacity(0.55), radius: 26, y: 14)
    }
    /// Petite flèche vers la zone éclairée.
    @ViewBuilder func arrow(_ side: Side, at a: CGFloat) -> some View {
        let sq = Rectangle().fill(Flat.card).frame(width: 12, height: 12).rotationEffect(.degrees(45))
        switch side {
        case .left: sq.offset(x: -6, y: a - 6)
        case .right: sq.offset(x: cardW - 6, y: a - 6)
        case .top: sq.offset(x: a - 6, y: -6)
        case .bottom: sq.offset(x: a - 6, y: cardSize.height - 6)
        case .none: EmptyView()
        }
    }
    /// Texte avec **gras** (Markdown simple).
    static func rich(_ s: String) -> AttributedString {
        var a = (try? AttributedString(markdown: s)) ?? AttributedString(s)
        for r in a.runs where r.inlinePresentationIntent?.contains(.stronglyEmphasized) == true { a[r.range].foregroundColor = Flat.text }
        return a
    }
}
