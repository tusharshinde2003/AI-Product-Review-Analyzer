export default function Navbar() {
  return (
    <nav className="w-full bg-white shadow-sm fixed top-0 left-0 z-50">
      <div className="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center">
        
        {/* Logo */}
        <div className="text-2xl font-bold text-indigo-600">
          Sentimeter
        </div>

        {/* Links */}
        <div className="hidden md:flex items-center gap-6 text-gray-600 font-medium">
          <a href="#" className="hover:text-indigo-600">How it Works</a>
          <a href="#" className="hover:text-indigo-600">Supported Sites</a>
          <a href="#" className="hover:text-indigo-600">Pricing</a>
        </div>

        {/* Actions */}
        <div className="flex items-center gap-4">
          <button className="text-gray-600 hover:text-indigo-600">
            Login
          </button>
          <button className="bg-indigo-600 text-white px-5 py-2 rounded-full hover:bg-indigo-700">
            Go Up
          </button>
        </div>

      </div>
    </nav>
  );
}
