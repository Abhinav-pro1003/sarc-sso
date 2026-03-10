import { useState } from "react";
import { pmp } from "../api/client.js";
import { Card, Input, Button, Alert, useForm, useAsync } from "../components/ui.jsx";

export default function RegisterPage({ onSwitchToLogin }) {
  const { values, set, reset } = useForm({
    username: "",
    name: "",
    roll_number: "",
    hostel_number: "",
    password: "",
    department: "",
    graduation_year: "",
    mentorship_goal: "",
  });

  const { loading, error, success, setSuccess, run } = useAsync();

  const handleSubmit = async () => {
    const payload = { ...values };
    if (payload.graduation_year) payload.graduation_year = Number(payload.graduation_year);
    else delete payload.graduation_year;

    await run(async () => {
      await pmp.register(payload);
      setSuccess("Registered successfully! You can now log in.");
      reset();
    });
  };

  return (
    <div className="auth-page">
      <div className="auth-logo">
        <div className="logo-icon">S</div>
        <span>SARC PMP Portal</span>
      </div>

      <Card title="Create Account" className="auth-card">
        <p className="auth-sub">
          Registration is handled via SARC's centralized SSO — your password is never stored in the
          PMP database.
        </p>

        <Alert type="error" message={error} />
        <Alert type="success" message={success} />

        <div className="form-grid">
          <Input label="Username" placeholder="e.g. john_doe" value={values.username} onChange={set("username")} />
          <Input label="Full Name" placeholder="John Doe" value={values.name} onChange={set("name")} />
          <Input
            label="Roll Number"
            placeholder="e.g. 22B1234"
            value={values.roll_number}
            onChange={set("roll_number")}
          />
          <Input
            label="Hostel Number"
            placeholder="e.g. H5"
            value={values.hostel_number}
            onChange={set("hostel_number")}
          />
          <Input
            label="Password"
            type="password"
            placeholder="Min 8 characters"
            value={values.password}
            onChange={set("password")}
          />
          <Input
            label="Department (optional)"
            placeholder="e.g. Computer Science"
            value={values.department}
            onChange={set("department")}
          />
          <Input
            label="Expected Graduation Year (optional)"
            type="number"
            placeholder="e.g. 2026"
            value={values.graduation_year}
            onChange={set("graduation_year")}
          />
        </div>

        <div className="field">
          <label className="field-label">Mentorship Goal (optional)</label>
          <textarea
            className="input"
            rows={2}
            placeholder="What do you hope to achieve through mentorship?"
            value={values.mentorship_goal}
            onChange={set("mentorship_goal")}
          />
        </div>

        <Button loading={loading} onClick={handleSubmit} style={{ width: "100%", marginTop: 8 }}>
          Register
        </Button>

        <p className="auth-switch">
          Already have an account?{" "}
          <button className="link-btn" onClick={onSwitchToLogin}>
            Log in
          </button>
        </p>
      </Card>
    </div>
  );
}
