import Navbar from "./components/Navbar";
import Home from "./pages/Home";

export default function App() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-50">
      <Navbar />

      {/* 🔑 Padding-top = navbar height */}
      <main className="pt-20">
        <Home />
      </main>
    </div>
  );
}
