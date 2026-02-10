export default function SummaryCard({ summary }) {
  return (
    <div className="bg-white rounded-2xl shadow-lg p-6">
      <h3 className="font-semibold mb-3">The Summary</h3>
      <p className="text-sm text-gray-600">{summary}</p>
    </div>
  );
}
