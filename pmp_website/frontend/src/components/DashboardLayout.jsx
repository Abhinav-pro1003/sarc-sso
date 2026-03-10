import { useAuth } from "../components/AuthContext.jsx";

const NAV_ITEMS = [
  { id: "profile", label: "My Profile", icon: "👤" },
  { id: "mentors", label: "Saved Mentors", icon: "🌟" },
  { id: "sessions", label: "Sessions", icon: "📅" },
  { id: "wishlist", label: "Wishlist", icon: "🎯" },
  { id: "resume", label: "Resume Portal", icon: "📄" },
];

export default function DashboardLayout({ activeTab, onTabChange, children }) {
  const { user, logout } = useAuth();

  return (
    <div className="dashboard">
      <aside className="sidebar">
        <div className="sidebar-header">
          <div className="logo-icon small">S</div>
          <div>
            <div className="sidebar-title">SARC PMP</div>
            <div className="sidebar-sub">Placement Mentorship</div>
          </div>
        </div>

        <nav className="sidebar-nav">
          {NAV_ITEMS.map((item) => (
            <button
              key={item.id}
              className={`nav-item ${activeTab === item.id ? "nav-active" : ""}`}
              onClick={() => onTabChange(item.id)}
            >
              <span className="nav-icon">{item.icon}</span>
              <span>{item.label}</span>
            </button>
          ))}
        </nav>

        <div className="sidebar-footer">
          <div className="user-chip">
            <div className="user-avatar">{user?.name?.[0] || "U"}</div>
            <div>
              <div className="user-name">{user?.name || "User"}</div>
              <div className="user-roll">{user?.roll_number || ""}</div>
            </div>
          </div>
          <button className="btn btn-ghost logout-btn" onClick={logout}>
            Sign out
          </button>
        </div>
      </aside>

      <main className="content">{children}</main>
    </div>
  );
}
