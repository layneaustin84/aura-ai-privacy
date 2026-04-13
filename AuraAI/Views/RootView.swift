import SwiftUI

struct RootView: View {
    @EnvironmentObject var settings: PrivacySettings

    var body: some View {
        if !settings.hasAcceptedAgeGate {
            AgeGateView()
        } else {
            TabView {
                ChatView()
                    .tabItem { Label("Chat", systemImage: "bubble.left.and.bubble.right.fill") }

                CrisisResourcesView()
                    .tabItem { Label("Crisis", systemImage: "cross.case.fill") }

                PrivacySettingsView()
                    .tabItem { Label("Privacy", systemImage: "lock.shield.fill") }
            }
        }
    }
}
