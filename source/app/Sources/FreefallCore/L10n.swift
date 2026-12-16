import Foundation

/// Simplified Chinese localization for the app's own text.
///
/// Pure SwiftUI literals (`Text("...")`, `Button("...")`, ...) are localized
/// automatically by SwiftUI through `zh-Hans.lproj/Localizable.strings` in the
/// app bundle. Anything held in a `String` (menus, alerts, formatted messages,
/// values returned by the core) goes through `L(...)` so it uses the same table.
///
/// Outside the app bundle (Swift tests, `freefall-client`) `L(...)` returns the
/// English key unless `FREEFALL_LANG=zh`/`zh-Hans` is set, so tests keep seeing
/// the English source strings.
public enum L10n {
    /// BCP-47 language tag for the app's UI. Default: Simplified Chinese.
    public static var language: String {
        let env = ProcessInfo.processInfo.environment
        if let raw = env["FREEFALL_LANG"]?.trimmingCharacters(in: .whitespacesAndNewlines), !raw.isEmpty {
            return raw
        }
        return "zh-Hans"
    }

    /// Whether translations are active in this process.
    public static var isEnabled: Bool {
        let raw = ProcessInfo.processInfo.environment["FREEFALL_LANG"]?
            .trimmingCharacters(in: .whitespacesAndNewlines).lowercased() ?? ""
        if raw == "en" || raw.hasPrefix("en-") || raw.hasPrefix("en_") { return false }
        // Our app bundle ships the zh-Hans table. Tests and headless tools do
        // not, so they stay English unless asked explicitly.
        if Bundle.main.bundleIdentifier == "ai.freefall.app" || zhHansBundle != nil { return true }
        return raw.hasPrefix("zh")
    }

    /// The bundled `zh-Hans.lproj` table, when the app bundle carries one.
    static let zhHansBundle: Bundle? = {
        let root = Bundle.main.bundleURL
        let candidates = [
            root.appendingPathComponent("Contents/Resources/zh-Hans.lproj"),
            root.appendingPathComponent("zh-Hans.lproj"),
        ]
        for url in candidates where FileManager.default.fileExists(atPath: url.path) {
            if let b = Bundle(url: url) { return b }
        }
        if let path = Bundle.main.path(forResource: "zh-Hans", ofType: "lproj"), let b = Bundle(path: path) {
            return b
        }
        return nil
    }()

    public static func string(_ key: String) -> String {
        guard isEnabled else { return key }
        if let b = zhHansBundle {
            let value = b.localizedString(forKey: key, value: key, table: "Localizable")
            if value != key { return value }
        }
        // Let the system resolve the bundle's preferred localization (the app
        // bundle declares zh-Hans as its development region).
        return Bundle.main.localizedString(forKey: key, value: key, table: nil)
    }
}

/// Localizes one exact string from the zh-Hans table (English key fallback).
public func L(_ key: String) -> String {
    L10n.string(key)
}

/// Localizes a format string and fills it with `args` (using the zh-Hans table).
public func L(_ format: String, _ args: CVarArg...) -> String {
    let translated = L10n.string(format)
    guard !args.isEmpty else { return translated }
    // No locale argument: Chinese locale grouping would turn 8765 into "8,765".
    return String(format: translated, arguments: args)
}
