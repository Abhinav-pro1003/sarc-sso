import { useEffect, useState } from "react";
import { pmp } from "../api/client.js";
import { Card, Alert, EmptyState } from "../components/ui.jsx";

function ProfileField({ label, value }) {
  return (
    <div className="profile-field">
      <span className="profile-label">{label}</span>
      <span className="profile-value">{value || <em className="muted">Not set</em>}</span>
    </div>
  );
}

export default function ProfileTab() {
  const [profile, setProfile] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    pmp
      .me()
      .then(setProfile)
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <div className="loading-msg">Loading profile…</div>;

  return (
    <div>
      <h1 className="page-title">My Profile</h1>
      <Alert type="error" message={error} />

      {profile && (
        <>
          <Card className="profile-hero">
            <div className="profile-avatar">{profile.name?.[0] || "U"}</div>
            <div>
              <div className="profile-name">{profile.name}</div>
              <div className="profile-roll">{profile.roll_number}</div>
            </div>
          </Card>

          <Card title="Identity (from Centralized Auth)">
            <div className="profile-grid">
              <ProfileField label="Username" value={profile.username} />
              <ProfileField label="Full Name" value={profile.name} />
              <ProfileField label="Roll Number" value={profile.roll_number} />
              <ProfileField label="Hostel Number" value={profile.hostel_number} />
            </div>
          </Card>

          <Card title="PMP Profile">
            <div className="profile-grid">
              <ProfileField label="Department" value={profile.department_name} />
              <ProfileField label="Expected Graduation" value={profile.graduation_year_expected} />
              <ProfileField label="Mentorship Goal" value={profile.mentorship_goal} />
              <ProfileField
                label="Member Since"
                value={
                  profile.created_at
                    ? new Date(profile.created_at).toLocaleDateString()
                    : undefined
                }
              />
            </div>
          </Card>
        </>
      )}
    </div>
  );
}
