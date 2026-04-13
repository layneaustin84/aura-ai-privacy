import SwiftUI

/// Surfaces the crisis hotlines listed in the Privacy Policy.
/// Tap-to-call is wired through `tel://` URLs for hotlines and
/// `sms://` for the Crisis Text Line.
struct CrisisResourcesView: View {
    private let resources: [CrisisResource] = [
        .init(title: "988 Suicide & Crisis Lifeline", subtitle: "Call or text 988 (U.S.)", action: .call("988")),
        .init(title: "Crisis Text Line", subtitle: "Text HOME to 741741", action: .text(number: "741741", body: "HOME")),
        .init(title: "Emergency Services", subtitle: "Call 911 (U.S.)", action: .call("911")),
        .init(title: "The Trevor Project", subtitle: "LGBTQ+ youth — 1-866-488-7386", action: .call("18664887386")),
        .init(title: "Veterans Crisis Line", subtitle: "Dial 988 then press 1", action: .call("988"))
    ]

    var body: some View {
        NavigationStack {
            List {
                Section {
                    Text("If you are in immediate danger, contact emergency services right away.")
                        .font(.footnote)
                        .foregroundStyle(.secondary)
                }

                Section("Crisis Resources") {
                    ForEach(resources) { resource in
                        Button {
                            open(resource.action)
                        } label: {
                            HStack {
                                VStack(alignment: .leading, spacing: 4) {
                                    Text(resource.title).font(.headline)
                                    Text(resource.subtitle).font(.subheadline).foregroundStyle(.secondary)
                                }
                                Spacer()
                                Image(systemName: resource.action.iconName)
                                    .foregroundStyle(.tint)
                            }
                            .contentShape(Rectangle())
                        }
                        .buttonStyle(.plain)
                    }
                }

                Section {
                    Text("Aura AI is not a replacement for licensed therapy or emergency services.")
                        .font(.footnote)
                        .foregroundStyle(.secondary)
                }
            }
            .navigationTitle("Crisis")
        }
    }

    private func open(_ action: CrisisResource.Action) {
        guard let url = action.url else { return }
        #if canImport(UIKit)
        UIApplication.shared.open(url)
        #endif
    }
}

private struct CrisisResource: Identifiable {
    let id = UUID()
    let title: String
    let subtitle: String
    let action: Action

    enum Action {
        case call(String)
        case text(number: String, body: String)

        var url: URL? {
            switch self {
            case .call(let number):
                return URL(string: "tel://\(number)")
            case .text(let number, let body):
                let encoded = body.addingPercentEncoding(withAllowedCharacters: .urlQueryAllowed) ?? body
                return URL(string: "sms:\(number)&body=\(encoded)")
            }
        }

        var iconName: String {
            switch self {
            case .call: return "phone.fill"
            case .text: return "message.fill"
            }
        }
    }
}
