import Foundation
import Combine

/// Local-only chat store. Messages are persisted to the app's Documents
/// directory and protected by iOS file-level encryption (`.complete`).
/// Conversations older than the user's configured retention window are
/// purged automatically on launch (see Privacy Policy §4.1).
final class ChatStore: ObservableObject {
    @Published private(set) var messages: [Message] = []

    private let fileURL: URL
    private let queue = DispatchQueue(label: "com.auraai.chatstore", qos: .utility)

    init(filename: String = "conversation.json") {
        let docs = FileManager.default.urls(for: .documentDirectory, in: .userDomainMask)[0]
        self.fileURL = docs.appendingPathComponent(filename)
        load()
    }

    func append(_ message: Message) {
        messages.append(message)
        save()
    }

    func clearAll() {
        messages.removeAll()
        save()
    }

    /// Removes messages older than `retentionDays` days.
    func purgeExpired(retentionDays: Int) {
        guard retentionDays > 0 else { return }
        let cutoff = Calendar.current.date(byAdding: .day, value: -retentionDays, to: Date()) ?? Date.distantPast
        let filtered = messages.filter { $0.createdAt >= cutoff }
        if filtered.count != messages.count {
            messages = filtered
            save()
        }
    }

    /// Exports the conversation as a JSON `Data` blob — supports the
    /// "right to portability" guarantee in the Privacy Policy §6.1.
    func exportJSON() -> Data? {
        let encoder = JSONEncoder()
        encoder.dateEncodingStrategy = .iso8601
        encoder.outputFormatting = [.prettyPrinted, .sortedKeys]
        return try? encoder.encode(messages)
    }

    // MARK: - Persistence

    private func load() {
        guard FileManager.default.fileExists(atPath: fileURL.path) else { return }
        do {
            let data = try Data(contentsOf: fileURL)
            let decoder = JSONDecoder()
            decoder.dateDecodingStrategy = .iso8601
            messages = try decoder.decode([Message].self, from: data)
        } catch {
            messages = []
        }
    }

    private func save() {
        let snapshot = messages
        let url = fileURL
        queue.async {
            let encoder = JSONEncoder()
            encoder.dateEncodingStrategy = .iso8601
            guard let data = try? encoder.encode(snapshot) else { return }
            try? data.write(to: url, options: [.atomic, .completeFileProtection])
        }
    }
}
