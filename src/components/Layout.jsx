import { Link, Outlet, useLocation } from "react-router-dom";

export default function Layout() {
  const location = useLocation();

  const isActive = (path) =>
    location.pathname === path ? "active-link" : "";

  return (
    <div className="layout">
      <aside className="sidebar">
        <h2>GestureX</h2>

        <Link to="/" className={isActive("/")}>
          Dashboard
        </Link>

        <Link to="/gestures" className={isActive("/gestures")}>
          Gestures
        </Link>

        <Link to="/stats" className={isActive("/stats")}>
          Dataset
        </Link>

        <Link to="/models" className={isActive("/models")}>
          Models
        </Link>
      </aside>

      <main className="content">
        <Outlet />
      </main>
    </div>
  );
}
