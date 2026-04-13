import Foundation
import Combine

/// User-facing privacy controls backed by `UserDefaults`.
/// Defaults follow the Privacy Policy §4.1 (90-day retention) and §8 (18+).
final class PrivacySettings: ObservableObject {
    private enum Key {
        static let retentionDays = "privacy.retentionDays"
        static let researchOptIn = "privacy.researchOptIn"
        static let analyticsOptIn = "privacy.analyticsOptIn"
        static let ageGateAccepted = "privacy.ageGateAccepted"
    }

    @Published var retentionDays: Int {
        didSet { UserDefaults.standard.set(retentionDays, forKey: Key.retentionDays) }
    }

    @Published var researchOptIn: Bool {
        didSet { UserDefaults.standard.set(researchOptIn, forKey: Key.researchOptIn) }
    }

    @Published var analyticsOptIn: Bool {
        didSet { UserDefaults.standard.set(analyticsOptIn, forKey: Key.analyticsOptIn) }
    }

    @Published var hasAcceptedAgeGate: Bool {
        didSet { UserDefaults.standard.set(hasAcceptedAgeGate, forKey: Key.ageGateAccepted) }
    }

    init() {
        let defaults = UserDefaults.standard
        let storedRetention = defaults.object(forKey: Key.retentionDays) as? Int
        self.retentionDays = storedRetention ?? 90
        self.researchOptIn = defaults.bool(forKey: Key.researchOptIn)
        self.analyticsOptIn = defaults.bool(forKey: Key.analyticsOptIn)
        self.hasAcceptedAgeGate = defaults.bool(forKey: Key.ageGateAccepted)
    }
}
