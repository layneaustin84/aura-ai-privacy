import SwiftUI

/// Enforces the 18+ requirement from Privacy Policy §8.
struct AgeGateView: View {
    @EnvironmentObject var settings: PrivacySettings
    @State private var declined = false

    var body: some View {
        VStack(spacing: 24) {
            Image(systemName: "lock.shield.fill")
                .font(.system(size: 64))
                .foregroundStyle(.tint)

            Text("Welcome to Aura AI")
                .font(.largeTitle.bold())

            Text("Aura AI provides emotional support for adults. To continue, please confirm you are 18 years or older.")
                .multilineTextAlignment(.center)
                .foregroundStyle(.secondary)
                .padding(.horizontal)

            VStack(spacing: 12) {
                Button {
                    settings.hasAcceptedAgeGate = true
                } label: {
                    Text("I am 18 or older")
                        .font(.headline)
                        .frame(maxWidth: .infinity)
                        .padding()
                }
                .buttonStyle(.borderedProminent)

                Button("I am under 18") {
                    declined = true
                }
                .foregroundStyle(.secondary)
            }
            .padding(.horizontal)

            if declined {
                Text("Aura AI is not available for users under 18. Please reach out to a trusted adult or one of the youth support resources listed in our crisis section.")
                    .font(.footnote)
                    .foregroundStyle(.red)
                    .multilineTextAlignment(.center)
                    .padding(.horizontal)
            }

            Spacer()
        }
        .padding(.top, 60)
    }
}
