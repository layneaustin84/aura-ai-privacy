# Aura AI — iOS App Scaffold

A SwiftUI starter for the **Aura AI Therapist Support Service** iPhone app.
This scaffold lives alongside `PRIVACY_POLICY.md` and implements the
user-facing privacy controls promised in that document.

## What's here

```
AuraAI/
├── App/
│   └── AuraAIApp.swift          # App entry, environment objects
├── Models/
│   └── Message.swift            # Codable chat message model
├── Storage/
│   ├── ChatStore.swift          # Local persistence + auto-purge + export
│   └── PrivacySettings.swift    # User retention / opt-in toggles
└── Views/
    ├── RootView.swift           # Tab navigation + age gate
    ├── AgeGateView.swift        # 18+ check (Privacy Policy §8)
    ├── ChatView.swift           # Conversation UI scaffold
    ├── CrisisResourcesView.swift# Tap-to-call hotlines (988, etc.)
    └── PrivacySettingsView.swift# Retention, export, delete-all
```

## Privacy features wired up

| Privacy Policy clause          | Implementation                                  |
| ------------------------------ | ----------------------------------------------- |
| §4.1 Encryption at rest        | `.completeFileProtection` when writing chats    |
| §4.1 90-day retention default  | `PrivacySettings.retentionDays` (default 90)    |
| §4.1 Configurable retention    | Picker in `PrivacySettingsView`                 |
| §6.1 Right to access/portability | `ChatStore.exportJSON()` + share sheet        |
| §6.1 Right to deletion         | "Delete all conversations" action               |
| §6.2 Opt-out of research       | Toggle in `PrivacySettingsView`                 |
| §7 Crisis resources            | `CrisisResourcesView` with tap-to-call          |
| §8 18+ age gate                | `AgeGateView` shown until accepted              |

## What's NOT here yet

- Xcode project file (`.xcodeproj` / Swift Package). To turn this into a
  buildable app, create a new SwiftUI iOS app in Xcode and drag the
  `AuraAI/` folder into it.
- Real LLM integration. `ChatView.send()` currently uses a placeholder
  echo response — wire this into the Anthropic API or your backend of
  choice.
- Unit / UI tests.
- App icon and launch screen assets.

## Next steps

1. Open Xcode → New Project → iOS App (SwiftUI) → drag `AuraAI/` in.
2. Replace the placeholder reply in `ChatView.send()` with a call to
   your therapy model.
3. Add tests covering `ChatStore.purgeExpired` and the export flow.
