export default function FakeReviewCard({ data }) {
  if (!data) return null;

  const riskColor =
    data.risk === "HIGH"
      ? "text-red-600"
      : data.risk === "MEDIUM"
      ? "text-yellow-500"
      : "text-green-600";

  return (
    <div className="bg-white rounded-2xl shadow-lg p-6 hover:scale-105 transition duration-300">
      <h3 className="text-lg font-semibold text-gray-900 mb-2">
        Fake Review Risk
      </h3>

      <p className={`text-3xl font-bold ${riskColor}`}>
        {data.risk}
      </p>

      {/* ✅ FIXED: score already in percentage */}
      <p className="text-sm text-gray-500 mt-1">
        Confidence Score: {data.score}%
      </p>

      <ul className="mt-4 space-y-1 text-sm text-gray-600 list-disc pl-4">
        {data.signals.map((signal, index) => (
          <li key={index}>{signal}</li>
        ))}
      </ul>
    </div>
  );
}
