import { Link } from "react-router-dom";

export default function Sidebar() {
  return (
    <div className="w-64 bg-gray-900 p-6 border-r border-gray-800">
      <h1 className="text-2xl font-bold mb-10">GestureX</h1>

      <nav className="space-y-4">
        <Link to="/" className="block hover:text-blue-400">
          Dashboard
        </Link>
        <Link to="/gestures" className="block hover:text-blue-400">
          Gestures
        </Link>
        <Link to="/stats" className="block hover:text-blue-400">
          Stats
        </Link>
        <Link to="/settings" className="block hover:text-blue-400">
          Settings
        </Link>
      </nav>
    </div>
  );
}
