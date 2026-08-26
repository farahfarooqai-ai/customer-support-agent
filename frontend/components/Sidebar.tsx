"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  LayoutDashboard,
  MessageSquare,
  MessagesSquare,
  Ticket,
  Package,
  LogOut,
} from "lucide-react";

const links = [
  {
    name: "Dashboard",
    href: "/dashboard",
    icon: LayoutDashboard,
  },
  {
    name: "Chat",
    href: "/chat",
    icon: MessageSquare,
  },
  {
    name: "Conversations",
    href: "/conversations",
    icon: MessagesSquare,
  },
  {
    name: "Tickets",
    href: "/tickets",
    icon: Ticket,
  },
  {
    name: "Orders",
    href: "/orders",
    icon: Package,
  },
];

export default function Sidebar() {
  const pathname = usePathname();

  function logout() {
    localStorage.removeItem("token");
    window.location.href = "/login";
  }

  return (
    <aside className="flex min-h-screen w-64 flex-col border-r bg-white p-4">
      <div className="mb-8 px-3">
        <h1 className="text-xl font-bold">
          Support Center
        </h1>
      </div>

      <nav className="space-y-1">
        {links.map((link) => {
          const Icon = link.icon;
          const active = pathname === link.href;

          return (
            <Link
              key={link.href}
              href={link.href}
              className={`flex items-center gap-3 rounded-lg px-3 py-3 text-sm ${
                active
                  ? "bg-slate-900 text-white"
                  : "text-slate-600 hover:bg-slate-100"
              }`}
            >
              <Icon size={18} />
              {link.name}
            </Link>
          );
        })}
      </nav>

      <button
        onClick={logout}
        className="mt-auto flex items-center gap-3 rounded-lg px-3 py-3 text-sm text-slate-600 hover:bg-slate-100"
      >
        <LogOut size={18} />
        Logout
      </button>
    </aside>
  );
}