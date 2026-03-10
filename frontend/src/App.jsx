import { useState } from "react";
import { AuthProvider, useAuth } from "./components/AuthContext.jsx";
import LoginPage from "./pages/LoginPage.jsx";
import RegisterPage from "./pages/RegisterPage.jsx";
import DashboardLayout from "./components/DashboardLayout.jsx";
import ProfileTab from "./pages/ProfileTab.jsx";
import MentorsTab from "./pages/MentorsTab.jsx";
import SessionsTab from "./pages/SessionsTab.jsx";
import WishlistTab from "./pages/WishlistTab.jsx";
import ResumeTab from "./pages/ResumeTab.jsx";

const TABS = {
  profile: <ProfileTab />,
  mentors: <MentorsTab />,
  sessions: <SessionsTab />,
  wishlist: <WishlistTab />,
  resume: <ResumeTab />,
};

function AppInner() {
  const { isAuthed } = useAuth();
  const [authView, setAuthView] = useState("login");
  const [activeTab, setActiveTab] = useState("profile");

  if (!isAuthed) {
    if (authView === "register") {
      return <RegisterPage onSwitchToLogin={() => setAuthView("login")} />;
    }
    return <LoginPage onSwitchToRegister={() => setAuthView("register")} />;
  }

  return (
    <DashboardLayout activeTab={activeTab} onTabChange={setActiveTab}>
      {TABS[activeTab]}
    </DashboardLayout>
  );
}

export default function App() {
  return (
    <AuthProvider>
      <AppInner />
    </AuthProvider>
  );
}
