// mCASTING — modèles déjà présents sur le Mac et dossier de rangement, partagés par l'appli et le serveur MCP.
// Le cache Hugging Face garde son fonctionnement habituel (TTSModel.has) ; ici : les dossiers partagés.
// Rien n'est jamais supprimé ni écrasé dans ces dossiers.
import Foundation
import CryptoKit

public final class ModelStore: @unchecked Sendable {
    /// Noms usuels d'un dossier central de modèles, cherchés dans le dossier personnel.
    static let centralNames = ["Modèles IA", "AI Models", "Modelos IA", "Modelli IA", "Models", "AI-Models"]
    static let skipped: Set<String> = ["node_modules", "site-packages", "venv", "__pycache__"]
    static let maxDepth = 6
    /// Posé dans un dossier créé par mCASTING : seul un tel dossier reçoit (ou reprend) un téléchargement.
    static let marker = ".mcasting-download"

    struct Hash: Codable { var size: Int64; var date: Double; var sha: String }
    struct State: Codable {
        var customDir: String?
        var found: [String: String] = [:]     // dépôt → dossier du modèle
        var hashes: [String: Hash] = [:]      // empreintes déjà calculées
        var owned: [String] = []              // dépôts que mCASTING a lui-même téléchargés dans le cache Hugging Face
    }

    public static let shared = ModelStore(stateFile: Paths.home.appendingPathComponent("models.json"),
                                          userHome: FileManager.default.homeDirectoryForCurrentUser)
    let stateFile: URL, userHome: URL, manifests: [String: ModelManifest]
    private let scanLock = NSLock(), writeLock = NSLock()

    init(stateFile: URL, userHome: URL, manifests: [String: ModelManifest] = ModelManifest.all) {
        self.stateFile = stateFile; self.userHome = userHome; self.manifests = manifests
    }

    private func load() -> State {
        (try? Data(contentsOf: stateFile)).flatMap { try? JSONDecoder().decode(State.self, from: $0) } ?? State()
    }
    private func update(_ change: (inout State) -> Void) {
        writeLock.lock(); defer { writeLock.unlock() }
        var s = load(); change(&s)
        try? FileManager.default.createDirectory(at: stateFile.deletingLastPathComponent(), withIntermediateDirectories: true)
        try? JSONEncoder().encode(s).write(to: stateFile, options: .atomic)
    }

    // MARK: dossiers
    private static func isDir(_ u: URL) -> Bool {
        var d: ObjCBool = false
        return FileManager.default.fileExists(atPath: u.path, isDirectory: &d) && d.boolValue
    }
    var centralDirs: [URL] { Self.centralNames.map { userHome.appendingPathComponent($0) }.filter(Self.isDir) }
    /// Dossier choisi dans les réglages (s'il est accessible).
    public var customDir: URL? { load().customDir.map { URL(fileURLWithPath: $0) }.flatMap { Self.isDir($0) ? $0 : nil } }
    /// Dossier partagé en cours : le choix des réglages, sinon un dossier central détecté. nil : cache Hugging Face.
    public var sharedDir: URL? { customDir ?? centralDirs.first }
    public func setCustomDir(_ dir: URL?) {
        update { $0.customDir = dir?.path }
        scan()
    }

    // MARK: recherche
    private static func size(_ u: URL) -> Int64? {
        // Les liens sont suivis (fichiers d'un cache rangé dans un dossier partagé).
        let real = u.resolvingSymlinksInPath()
        return (try? FileManager.default.attributesOfItem(atPath: real.path))?[.size] as? Int64
    }
    private func complete(_ dir: URL, _ repo: String) -> Bool {
        guard let m = manifests[repo] else { return false }
        return m.files.allSatisfy { Self.size(dir.appendingPathComponent($0.path)) == $0.size }
    }
    /// Dossier où le modèle a été trouvé, s'il y est toujours (tailles seulement : aucun calcul lourd).
    public func cached(_ repo: String) -> URL? {
        guard let p = load().found[repo] else { return nil }
        let dir = URL(fileURLWithPath: p)
        return complete(dir, repo) ? dir : nil
    }

    private func sha256(_ url: URL, _ memo: inout [String: Hash]) -> String? {
        let real = url.resolvingSymlinksInPath()
        guard let a = try? FileManager.default.attributesOfItem(atPath: real.path), let size = a[.size] as? Int64 else { return nil }
        let date = (a[.modificationDate] as? Date)?.timeIntervalSince1970 ?? 0
        if let h = memo[real.path], h.size == size, h.date == date { return h.sha }
        guard let f = try? FileHandle(forReadingFrom: real) else { return nil }
        defer { try? f.close() }
        var hasher = SHA256()
        while autoreleasepool(invoking: { () -> Bool in
            guard let d = try? f.read(upToCount: 4 << 20), !d.isEmpty else { return false }
            hasher.update(data: d); return true
        }) {}
        let sha = hasher.finalize().map { String(format: "%02x", $0) }.joined()
        memo[real.path] = Hash(size: size, date: date, sha: sha)
        return sha
    }
    private func matches(_ dir: URL, _ repo: String, _ memo: inout [String: Hash]) -> Bool {
        guard complete(dir, repo), let m = manifests[repo] else { return false }
        return m.files.allSatisfy { f in f.sha256 == nil || sha256(dir.appendingPathComponent(f.path), &memo) == f.sha256 }
    }

    private func collect(_ dir: URL, _ sizes: Set<Int64>, _ depth: Int, _ out: inout [Int64: [URL]]) {
        let keys: [URLResourceKey] = [.isDirectoryKey, .isSymbolicLinkKey]
        for u in (try? FileManager.default.contentsOfDirectory(at: dir, includingPropertiesForKeys: keys)) ?? [] {
            let v = try? u.resourceValues(forKeys: Set(keys))
            let name = u.lastPathComponent
            // Les dossiers liés ne sont pas suivis (boucles) ; les fichiers liés le sont.
            if v?.isDirectory == true {
                if depth < Self.maxDepth, !name.hasPrefix("."), !Self.skipped.contains(name) { collect(u, sizes, depth + 1, &out) }
            } else if let s = Self.size(u), sizes.contains(s) {
                out[s, default: []].append(u)
            }
        }
    }

    /// Cherche chaque modèle du catalogue : dossier choisi, dossiers centraux, ComfyUI. Peut calculer des empreintes
    /// (plusieurs secondes) : jamais sur le fil principal.
    public func scan() {
        scanLock.lock(); defer { scanLock.unlock() }
        // Le plus gros fichier identifie le modèle.
        let main = manifests.compactMapValues { m in m.files.max { $0.size < $1.size } }
        let sizes = Set(main.values.map(\.size))
        let state = load()
        var memo = state.hashes, found: [String: String] = [:]
        let custom = state.customDir.map { [URL(fileURLWithPath: $0)] } ?? []
        for root in custom + centralDirs + [userHome.appendingPathComponent("ComfyUI/models")] {
            var bySize: [Int64: [URL]] = [:]
            collect(root, sizes, 0, &bySize)
            for (repo, f) in main where found[repo] == nil {
                for file in (bySize[f.size] ?? []).sorted(by: { $0.path < $1.path }) {
                    let suffix = "/" + f.path
                    guard file.path.hasSuffix(suffix) else { continue }
                    let dir = URL(fileURLWithPath: String(file.path.dropLast(suffix.count)))
                    if matches(dir, repo, &memo) { found[repo] = dir.path; break }
                }
            }
        }
        update { $0.found = found; $0.hashes = memo }
    }

    // MARK: téléchargement
    /// Dossier où télécharger : dans le dossier partagé, jamais par-dessus un dossier qui n'est pas à mCASTING.
    /// nil : pas de dossier partagé, le cache Hugging Face reste la destination.
    public func downloadTarget(_ repo: String) -> URL? {
        guard let root = sharedDir, manifests[repo] != nil else { return nil }
        let base = repo.split(separator: "/").last.map(String.init) ?? repo
        var n = 1
        while true {
            let dir = root.appendingPathComponent(n == 1 ? base : "\(base)-\(n)")
            if !FileManager.default.fileExists(atPath: dir.path) { return dir }
            let inside = (try? FileManager.default.contentsOfDirectory(atPath: dir.path))?.filter { $0 != ".DS_Store" }
            let mine = (try? String(contentsOf: dir.appendingPathComponent(Self.marker), encoding: .utf8)) == repo
            if let inside, inside.isEmpty || mine { return dir }
            n += 1
        }
    }
    public func prepareTarget(_ dir: URL, _ repo: String) throws {
        try FileManager.default.createDirectory(at: dir, withIntermediateDirectories: true)
        try Data(repo.utf8).write(to: dir.appendingPathComponent(Self.marker))
    }
    /// Contrôle (taille puis SHA-256) et mémorise un modèle téléchargé.
    public func register(_ dir: URL, _ repo: String) -> Bool {
        scanLock.lock(); defer { scanLock.unlock() }
        var memo = load().hashes
        guard matches(dir, repo, &memo) else { return false }
        update { $0.found[repo] = dir.path; $0.hashes = memo }
        return true
    }

    // MARK: propriété des copies du cache Hugging Face
    public func isOwned(_ repo: String) -> Bool { load().owned.contains(repo) }
    public func setOwned(_ repo: String, _ owned: Bool) {
        update { s in s.owned.removeAll { $0 == repo }; if owned { s.owned.append(repo) } }
    }
}
