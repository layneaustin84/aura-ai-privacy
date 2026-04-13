import SwiftUI

@main
struct AuraAIApp: App {
    @StateObject private var chatStore = ChatStore()
    @StateObject private var settings = PrivacySettings()

    var body: some Scene {
        WindowGroup {
            RootView()
                .environmentObject(chatStore)
                .environmentObject(settings)
                .onAppear {
                    chatStore.purgeExpired(retentionDays: settings.retentionDays)
                }
        }
    }
}
