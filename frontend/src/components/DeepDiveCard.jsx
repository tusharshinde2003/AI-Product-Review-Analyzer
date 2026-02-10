export default function DeepDiveCard({ keywords }) {
  if (!keywords || keywords.length === 0) return null;

  return (
    <div className="bg-white rounded-2xl shadow-lg p-6">
      <h3 className="font-semibold mb-3">Deep Dive</h3>
      <div className="flex flex-wrap gap-2">
        {keywords.map((word, i) => (
          <span
            key={i}
            className="bg-indigo-100 text-indigo-700 px-3 py-1 rounded-full text-xs"
          >
            {word}
          </span>
        ))}
      </div>
    </div>
  );
}
