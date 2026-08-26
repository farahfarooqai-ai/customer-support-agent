const API_URL = process.env.NEXT_PUBLIC_API_URL;

async function request(
  endpoint: string,
  options: RequestInit = {}
) {
  const token =
    typeof window !== "undefined"
      ? localStorage.getItem("token")
      : null;

  const headers: HeadersInit = {
    "Content-Type": "application/json",
    ...(options.headers || {}),
  };

  if (token) {
    (headers as Record<string, string>).Authorization =
      `Bearer ${token}`;
  }

  const response = await fetch(`${API_URL}${endpoint}`, {
    ...options,
    headers,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));

    throw new Error(
      error.detail || "Something went wrong"
    );
  }

  return response.json();
}

export async function login(
  email: string,
  password: string
) {
  return request("/auth/login", {
    method: "POST",
    body: JSON.stringify({
      email,
      password,
    }),
  });
}

export async function signup(
  name: string,
  email: string,
  password: string
) {
  return request("/auth/signup", {
    method: "POST",
    body: JSON.stringify({
      name,
      email,
      password,
    }),
  });
}

export async function sendMessage(
  conversationId: string,
  message: string
) {
  return request("/chat", {
    method: "POST",
    body: JSON.stringify({
      conversation_id: conversationId,
      message,
    }),
  });
}

export async function getConversations() {
  return request("/conversations");
}

export async function getOrders() {
  return request("/orders");
}

export async function getTickets() {
  return request("/tickets");
}

export async function createTicket(
  subject: string,
  message: string
) {
  return request("/tickets", {
    method: "POST",
    body: JSON.stringify({
      subject,
      message,
    }),
  });
}