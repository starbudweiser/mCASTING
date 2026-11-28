// mCASTING — présence de l'appli : Dock, barre de menus, ou les deux (réglage).
// Sur le modèle de hERALD : le menu de l'icône est ouvert par l'appli elle-même, juste sous l'icône
// (jamais `statusItem.menu`, que macOS ouvre loin de l'icône sur plusieurs écrans).
import AppKit
import SwiftUI

enum IconMode: String, CaseIterable, Identifiable {
    case dock, menubar, both
    var id: String { rawValue }
    var label: String { L.t("icon.\(rawValue)") }
    var showsDock: Bool { self != .menubar }
    var showsMenuBar: Bool { self != .dock }
    static let key = "iconMode"
    /// Par défaut : les deux (comportement des versions précédentes).
    static var current: IconMode {
        get { IconMode(rawValue: UserDefaults.standard.string(forKey: key) ?? "") ?? .both }
        set { UserDefaults.standard.set(newValue.rawValue, forKey: key) }
    }
}

@MainActor
final class Presence: NSObject {
    static let shared = Presence()
    var openMain: (() -> Void)?
    private var item: NSStatusItem?

    /// Applique le réglage : présence dans le Dock (politique d'activation) et icône de la barre de menus.
    func apply() {
        let m = IconMode.current
        let wanted: NSApplication.ActivationPolicy = m.showsDock ? .regular : .accessory
        if NSApp.activationPolicy() != wanted {
            NSApp.setActivationPolicy(wanted)
            // sans Dock, la fenêtre ouverte doit rester devant (sinon elle passe derrière l'appli active)
            if !m.showsDock, let w = NSApp.windows.first(where: { $0.canBecomeMain && $0.isVisible }) { w.orderFront(nil) }
        }
        if m.showsMenuBar { install() } else { remove() }
    }
    func set(_ m: IconMode) { IconMode.current = m; apply() }

    private func install() {
        if item == nil { item = NSStatusBar.system.statusItem(withLength: NSStatusItem.squareLength) }
        guard let b = item?.button else { return }
        b.image = Self.icon
        b.imagePosition = .imageOnly
        b.toolTip = "mCASTING"
        item?.menu = nil
        b.target = self
        b.action = #selector(clicked)
        b.sendAction(on: [.leftMouseUp, .rightMouseUp])
    }
    private func remove() { if let it = item { NSStatusBar.system.removeStatusItem(it) }; item = nil }

    /// Micro en couleur (orange de mCASTING), sans fond, à la demande de l'auteur.
    static let icon: NSImage = {
        let c = NSColor(srgbRed: 0xd9 / 255, green: 0x62 / 255, blue: 0x2b / 255, alpha: 1)
        let base = NSImage(systemSymbolName: "mic.fill", accessibilityDescription: "mCASTING") ?? NSImage()
        let i = base.withSymbolConfiguration(NSImage.SymbolConfiguration(paletteColors: [c]).applying(NSImage.SymbolConfiguration(pointSize: 13, weight: .semibold))) ?? base
        i.isTemplate = false; return i
    }()

    /// Clic (gauche ou droit) : menu, ouvert juste sous l'icône, sur l'écran de l'icône.
    @objc private func clicked() {
        guard let b = item?.button else { return }
        let menu = makeMenu()
        if let w = b.window {
            let r = w.convertToScreen(b.convert(b.bounds, to: nil))
            var x = r.minX
            if let sc = w.screen ?? NSScreen.screens.first(where: { $0.frame.intersects(r) }) { x = min(max(x, sc.frame.minX), sc.frame.maxX - menu.size.width - 4) }
            menu.popUp(positioning: nil, at: NSPoint(x: x, y: r.minY - 4), in: nil)
        } else {
            menu.popUp(positioning: nil, at: NSPoint(x: 0, y: b.isFlipped ? b.bounds.maxY + 4 : -4), in: b)
        }
    }

    private func makeMenu() -> NSMenu {
        let s = AppState.shared, menu = NSMenu()
        func add(_ t: String, _ a: Selector?) -> NSMenuItem { let i = NSMenuItem(title: t, action: a, keyEquivalent: ""); i.target = self; menu.addItem(i); return i }
        if let p = s.project { add(L.t("menu.project", p.name, p.castCount, p.characters.count), nil).isEnabled = false }
        if s.busy { add(L.t("menu.busy", s.task), nil).isEnabled = false }
        if s.project != nil || s.busy { menu.addItem(.separator()) }
        _ = add(L.t("menu.open"), #selector(open))
        _ = add(L.t("menu.setup"), #selector(setup))
        menu.addItem(.separator())
        let icon = NSMenuItem(title: L.t("set.icon"), action: nil, keyEquivalent: ""), sub = NSMenu()
        for m in IconMode.allCases {
            let it = NSMenuItem(title: m.label, action: #selector(choose(_:)), keyEquivalent: "")
            it.target = self; it.representedObject = m.rawValue; it.state = m == IconMode.current ? .on : .off
            sub.addItem(it)
        }
        icon.submenu = sub; menu.addItem(icon)
        menu.addItem(.separator())
        _ = add(L.t("menu.about"), #selector(about))
        _ = add(L.t("menu.quit"), #selector(quit))
        return menu
    }

    @objc private func choose(_ sender: NSMenuItem) {
        guard let raw = sender.representedObject as? String, let m = IconMode(rawValue: raw) else { return }
        set(m)
        if m == .dock { open() }      // plus d'icône dans la barre : la fenêtre reste accessible par le Dock
    }
    @objc func open() { NSApp.activate(ignoringOtherApps: true); openMain?() }
    @objc private func setup() { open(); SetupModel.shared.start(quick: false) }
    @objc private func about() { About.show() }
    @objc private func quit() { NSApp.terminate(nil) }
}
