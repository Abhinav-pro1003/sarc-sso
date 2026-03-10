const AUTH_BASE = import.meta.env.VITE_AUTH_API_BASE_URL || "http://localhost:8000";
const PMP_BASE = import.meta.env.VITE_PMP_API_BASE_URL || "http://localhost:8001";

function getToken() {
  return sessionStorage.getItem("pmp_token");
}

async function request(url, options = {}) {
  const token = getToken();
  const headers = { "Content-Type": "application/json", ...(options.headers || {}) };
  if (token) headers.Authorization = `Bearer ${token}`;

  const res = await fetch(url, { ...options, headers });
  if (res.status === 204) return null;
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    const msg =
      data?.error?.message ||
      data?.detail ||
      (Array.isArray(data) ? data.join(", ") : null) ||
      Object.values(data || {}).flat().join(", ") ||
      "Request failed";
    throw new Error(msg);
  }
  return data;
}

// Auth service
export const auth = {
  register: (payload) =>
    request(`${AUTH_BASE}/api/auth/register/`, { method: "POST", body: JSON.stringify(payload) }),
  login: (payload) =>
    request(`${AUTH_BASE}/api/auth/login/`, { method: "POST", body: JSON.stringify(payload) }),
  refresh: (refresh) =>
    request(`${AUTH_BASE}/api/auth/refresh/`, { method: "POST", body: JSON.stringify({ refresh }) }),
};

// PMP service
export const pmp = {
  register: (payload) =>
    request(`${PMP_BASE}/api/pmp/register/`, { method: "POST", body: JSON.stringify(payload) }),
  me: () => request(`${PMP_BASE}/api/pmp/me/`),

  // Mentors
  listMentors: () => request(`${PMP_BASE}/api/pmp/mentors/`),
  addMentor: (payload) =>
    request(`${PMP_BASE}/api/pmp/mentors/`, { method: "POST", body: JSON.stringify(payload) }),

  // Sessions
  listSessions: () => request(`${PMP_BASE}/api/pmp/sessions/`),
  addSession: (payload) =>
    request(`${PMP_BASE}/api/pmp/sessions/`, { method: "POST", body: JSON.stringify(payload) }),

  // Wishlist
  listWishlist: () => request(`${PMP_BASE}/api/pmp/wishlist/`),
  addWishlist: (payload) =>
    request(`${PMP_BASE}/api/pmp/wishlist/`, { method: "POST", body: JSON.stringify(payload) }),

  // Resume (role-header based)
  uploadResume: (payload, role, rollNumber) =>
    request(`${PMP_BASE}/api/resume/upload/`, {
      method: "POST",
      body: JSON.stringify(payload),
      headers: { "X-User-Role": role, "X-User-Roll-Number": rollNumber },
    }),
  listVersions: (roll_number, role, rollNumber) =>
    request(`${PMP_BASE}/api/resume/versions/?roll_number=${roll_number}`, {
      headers: { "X-User-Role": role, "X-User-Roll-Number": rollNumber },
    }),
  addFeedback: (payload, role, rollNumber) =>
    request(`${PMP_BASE}/api/resume/feedback/`, {
      method: "POST",
      body: JSON.stringify(payload),
      headers: { "X-User-Role": role, "X-User-Roll-Number": rollNumber },
    }),
  feedbackHistory: (roll_number, role, rollNumber) =>
    request(`${PMP_BASE}/api/resume/feedback-history/?roll_number=${roll_number}`, {
      headers: { "X-User-Role": role, "X-User-Roll-Number": rollNumber },
    }),
};
