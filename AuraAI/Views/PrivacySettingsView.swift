import SwiftUI

struct PrivacySettingsView: View {
    @EnvironmentObject var settings: PrivacySettings
    @EnvironmentObject var chatStore: ChatStore

    @State private var showingDeleteConfirm = false
    @State private var exportItem: ExportItem?

    var body: some View {
        NavigationStack {
            Form {
                Section("Data Retention") {
                    Picker("Auto-delete after", selection: $settings.retentionDays) {
                        Text("7 days").tag(7)
                        Text("30 days").tag(30)
                        Text("90 days (default)").tag(90)
                        Text("Never").tag(0)
                    }
                    Text("Conversations older than your selection are removed automatically each time the app launches.")
                        .font(.footnote)
                        .foregroundStyle(.secondary)
                }

                Section("Optional Data Use") {
                    Toggle("Contribute anonymized data to research", isOn: $settings.researchOptIn)
                    Toggle("Share usage analytics", isOn: $settings.analyticsOptIn)
                    Text("Both are off by default. You can change these anytime.")
                        .font(.footnote)
                        .foregroundStyle(.secondary)
                }

                Section("Your Data") {
                    Button {
                        if let data = chatStore.exportJSON() {
                            exportItem = ExportItem(data: data)
                        }
                    } label: {
                        Label("Export my conversations", systemImage: "square.and.arrow.up")
                    }

                    Button(role: .destructive) {
                        showingDeleteConfirm = true
                    } label: {
                        Label("Delete all conversations", systemImage: "trash")
                    }
                }

                Section("About") {
                    NavigationLink {
                        PrivacyPolicyView()
                    } label: {
                        Label("Privacy Policy", systemImage: "doc.text")
                    }
                    LabeledContent("Version", value: "0.1.0")
                }
            }
            .navigationTitle("Privacy")
            .confirmationDialog(
                "Delete all conversations? This cannot be undone.",
                isPresented: $showingDeleteConfirm,
                titleVisibility: .visible
            ) {
                Button("Delete", role: .destructive) { chatStore.clearAll() }
                Button("Cancel", role: .cancel) {}
            }
            .sheet(item: $exportItem) { item in
                ShareSheet(activityItems: [item.tempURL])
            }
        }
    }
}

private struct ExportItem: Identifiable {
    let id = UUID()
    let data: Data

    var tempURL: URL {
        let url = FileManager.default.temporaryDirectory
            .appendingPathComponent("aura-ai-export-\(id.uuidString.prefix(6)).json")
        try? data.write(to: url, options: [.atomic, .completeFileProtection])
        return url
    }
}

#if canImport(UIKit)
import UIKit

struct ShareSheet: UIViewControllerRepresentable {
    let activityItems: [Any]
    func makeUIViewController(context: Context) -> UIActivityViewController {
        UIActivityViewController(activityItems: activityItems, applicationActivities: nil)
    }
    func updateUIViewController(_ uiViewController: UIActivityViewController, context: Context) {}
}
#endif

private struct PrivacyPolicyView: View {
    var body: some View {
        ScrollView {
            Text(Self.policyText)
                .font(.body)
                .padding()
        }
        .navigationTitle("Privacy Policy")
        .navigationBarTitleDisplayMode(.inline)
    }

    private static let policyText = """
    Aura AI is committed to safeguarding your privacy. The full Privacy \
    Policy is shipped with the app. Highlights:

    • Conversations are stored locally and encrypted at rest.
    • Default retention is 90 days; you can shorten or disable it.
    • You can export or delete your data at any time.
    • Aura AI is not a replacement for licensed mental-health care.
    • For emergencies, see the Crisis tab or dial 988 (U.S.).

    See PRIVACY_POLICY.md in the app bundle for the full text.
    """
}
