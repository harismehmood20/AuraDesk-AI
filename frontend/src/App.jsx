
import CustomerChatWidget from "./CustomerChatWidget";
import { useState, useEffect, useCallback } from "react";
import {
  LayoutDashboard,
  Inbox,
  Users,
  ChartNoAxesCombined,
  Settings,
  Search,
  Plus,
  MoreHorizontal,
  Paperclip,
  Smile,
  Send,
  Sparkles,
  CheckCheck,
  MessageCircle,
  Bot,
  ChevronDown,
  Zap,
} from "lucide-react";

const API = "http://127.0.0.1:8000";

const initialChats = [
  {
    id: 1,
    name: "Sarah Johnson",
    initials: "SJ",
    color: "bg-purple-100 text-purple-700",
    subject: "Duplicate payment",
    message: "I was charged twice for my recent purchase. Can you help?",
    time: "10:42 AM",
    category: "PAYMENT",
    priority: "High",
    status: "Open",
    messages: [
      { from: "customer", text: "Hello, I need help with my recent order." },
      {
        from: "customer",
        text: "I was charged twice for my recent purchase. Can you help?",
      },
    ],
  },
  {
    id: 2,
    name: "Michael Smith",
    initials: "MS",
    color: "bg-red-100 text-red-700",
    subject: "Account security issue",
    message: "Someone accessed my account without permission!",
    time: "10:25 AM",
    category: "ACCOUNT",
    priority: "Critical",
    status: "Open",
    messages: [
      { from: "customer", text: "I received a strange notification." },
      {
        from: "customer",
        text: "Someone accessed my account without permission!",
      },
    ],
  },
  {
    id: 3,
    name: "Emma Wilson",
    initials: "EW",
    color: "bg-emerald-100 text-emerald-700",
    subject: "Order tracking",
    message: "Could you tell me where my order is?",
    time: "9:58 AM",
    category: "DELIVERY",
    priority: "Low",
    status: "Pending",
    messages: [
      { from: "customer", text: "Could you tell me where my order is?" },
    ],
  },
  {
    id: 4,
    name: "David Brown",
    initials: "DB",
    color: "bg-amber-100 text-amber-700",
    subject: "Refund status",
    message: "My refund has not arrived yet.",
    time: "9:32 AM",
    category: "REFUND",
    priority: "Medium",
    status: "Open",
    messages: [
      { from: "customer", text: "My refund has not arrived yet." },
    ],
  },
];

const priorityStyle = {
  Critical: "bg-red-50 text-red-700 border-red-100",
  High: "bg-orange-50 text-orange-700 border-orange-100",
  Medium: "bg-amber-50 text-amber-700 border-amber-100",
  Low: "bg-emerald-50 text-emerald-700 border-emerald-100",
};

function mapBackendTicket(ticket) {
  const customerName = ticket.customer_name || "Customer";

  return {
    id: ticket.ticket_id,
    ticketId: ticket.ticket_id,
    name: customerName,
    customerEmail: ticket.customer_email || "",
    initials: customerName
      .split(" ")
      .filter(Boolean)
      .map((part) => part[0])
      .join("")
      .slice(0, 2)
      .toUpperCase(),
    color: "bg-emerald-100 text-emerald-700",
    subject: ticket.category || "New ticket",
    message: ticket.latest_message || "",
    time: "Recent",
    category: ticket.category || "GENERAL",
    priority: ticket.priority || "Medium",
    status: ticket.status || "Open",
    messages: (ticket.messages || []).map((item) => ({
      from: item.sender,
      text: item.message,
      time: item.time || null,
    })),
  };
}


export default function App() {
  const [chats, setChats] = useState(initialChats);
    const [activeView, setActiveView] = useState("inbox");
  const [dashboardStats, setDashboardStats] = useState(null);
  const [statsLoading, setStatsLoading] = useState(false);
  const [statsError, setStatsError] = useState("");
  const [selectedId, setSelectedId] = useState(null);
  const [message, setMessage] = useState("");
  const [search, setSearch] = useState("");
  const [filter, setFilter] = useState("All");
  

  const [reply, setReply] = useState(
    "Select a ticket and analyze it to generate a suggested response."
  );

  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [sending, setSending] = useState(false);
  const [connectionError, setConnectionError] = useState("");

  // Select the first available ticket when the dashboard loads.
  const selectedChat =
    chats.find((chat) => chat.id === selectedId) || chats[0] || null;

  // Load backend tickets and keep the inbox synchronized.
  const loadTickets = useCallback(async () => {
    try {
      const response = await fetch(`${API}/tickets`);

      if (!response.ok) {
        throw new Error("Could not load tickets.");
      }

      const data = await response.json();
      const backendTickets = Array.isArray(data.tickets)
        ? data.tickets
        : [];

      const backendChats = backendTickets.map(mapBackendTicket);

      setChats((currentChats) => {
        const sampleChats = currentChats.filter(
          (chat) => !chat.ticketId
        );

        return [...backendChats, ...sampleChats];
      });

      setSelectedId((currentId) => {
  const existsInBackend = backendChats.some(
    (chat) => chat.id === currentId
  );

  const existsInSamples = initialChats.some(
    (chat) => chat.id === currentId
  );

  // Keep the currently selected chat if it still exists.
  if (existsInBackend || existsInSamples) {
    return currentId;
  }

  // Select a default chat only when nothing is selected.
  return backendChats[0]?.id ?? initialChats[0]?.id ?? null;
});
      setConnectionError("");
    } catch (error) {
      console.error("Ticket loading error:", error);
      setConnectionError(
        "Could not connect to the backend. Check that the server is running."
      );
    }
  }, []);
const updateTicketStatus = async (ticketId, newStatus) => {
  try {
    const response = await fetch(
      `${API}/tickets/${ticketId}/status`,
      {
        method: "PATCH",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          status: newStatus,
        }),
      }
    );

    if (!response.ok) {
      throw new Error("Failed to update ticket status.");
    }

    await loadTickets();
  } catch (error) {
    console.error("Status update error:", error);
    alert("Could not update ticket status.");
  }
};
  useEffect(() => {
    loadTickets();

    // Refresh tickets to receive new customer messages and replies.
    const interval = setInterval(loadTickets, 3000);



    return () => clearInterval(interval);
  }, [loadTickets]);

  const filteredChats = chats.filter((chat) => {
    const matchesSearch =
      chat.name.toLowerCase().includes(search.toLowerCase()) ||
      chat.message.toLowerCase().includes(search.toLowerCase()) ||
      chat.category.toLowerCase().includes(search.toLowerCase());

    const matchesFilter =
      filter === "All" || chat.status === filter;

    return matchesSearch && matchesFilter;
  });

  // Send an agent reply.
  async function sendMessage() {
    if (!message.trim() || !selectedChat || sending) return;

    const text = message.trim();

    const ticketId =
      selectedChat.ticketId ||
      (typeof selectedChat.id === "string"
        ? selectedChat.id
        : null);

    // Sample tickets are local demonstration data.
    if (!ticketId) {
      const newMessage = {
        from: "agent",
        text,
      };

      setChats((previous) =>
        previous.map((chat) =>
          chat.id === selectedChat.id
            ? {
                ...chat,
                messages: [...chat.messages, newMessage],
                message: text,
                time: "Just now",
                status: "Answered",
              }
            : chat
        )
      );

      setMessage("");
      return;
    }

    try {
      setSending(true);

      const response = await fetch(
        `${API}/tickets/${ticketId}/agent-replies`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({ message: text }),
        }
      );

      const data = await response.json();

      if (!response.ok || data.error) {
        throw new Error(
          data.detail || data.error || "Failed to send reply."
        );
      }

      const updatedTicket = data.ticket;

      if (updatedTicket) {
        const updatedChat = mapBackendTicket(updatedTicket);

        setChats((previous) =>
          previous.map((chat) =>
            chat.id === selectedChat.id
              ? updatedChat
              : chat
          )
        );
      } else {
        // If the endpoint does not return the updated ticket,
        // retrieve the latest conversation from the backend.
        const detailResponse = await fetch(
          `${API}/tickets/${ticketId}`
        );

        const latestTicket = await detailResponse.json();

        if (!detailResponse.ok || latestTicket.error) {
          throw new Error("Reply sent, but ticket refresh failed.");
        }

        const updatedChat = mapBackendTicket(latestTicket);

        setChats((previous) =>
          previous.map((chat) =>
            chat.id === selectedChat.id
              ? updatedChat
              : chat
          )
        );
      }

      setMessage("");
    } catch (error) {
      console.error("Agent reply error:", error);
      alert(error.message || "Could not send reply.");
    } finally {
      setSending(false);
    }
  }

  // Analyze the latest customer message using the ML model and rules.
  async function analyzeTicket() {
    if (!selectedChat || loading) return;

    const latestCustomerMessage = [...selectedChat.messages]
      .reverse()
      .find((item) => item.from === "customer");

    if (!latestCustomerMessage) {
      setAnalysis({
        error: "No customer message is available to analyze.",
      });
      return;
    }

    try {
      setLoading(true);
      setAnalysis(null);

      const response = await fetch(`${API}/predict`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message: latestCustomerMessage.text,
        }),
      });

      const result = await response.json();

      if (!response.ok) {
        throw new Error(
          result.detail || "Ticket analysis failed."
        );
      }

      const predictions = result.final_predictions;

      setAnalysis(predictions);

      setChats((previous) =>
        previous.map((chat) =>
          chat.id === selectedChat.id
            ? {
                ...chat,
                category: predictions.category,
                priority: predictions.priority,
              }
            : chat
        )
      );

      if (result.suggested_response) {
        setReply(result.suggested_response);
      }
    } catch (error) {
      console.error("Analysis error:", error);
      setAnalysis({
        error:
          error.message ||
          "Could not connect to AuraDesk AI backend.",
      });
    } finally {
      setLoading(false);
    }
  }

  // Dashboard metrics are calculated from persisted PostgreSQL tickets only.
  const databaseTickets = chats.filter((chat) => Boolean(chat.ticketId));
  const dashboardCounts = {
    total: databaseTickets.length,
    open: databaseTickets.filter((ticket) => ticket.status === "Open").length,
    pending: databaseTickets.filter((ticket) => ticket.status === "Pending").length,
    answered: databaseTickets.filter((ticket) => ticket.status === "Answered").length,
    resolved: databaseTickets.filter((ticket) => ticket.status === "Resolved").length,
  };
  const priorityCounts = ["Critical", "High", "Medium", "Low"].map((priority) => ({
    label: priority,
    count: databaseTickets.filter((ticket) => ticket.priority === priority).length,
    color: { Critical: "bg-red-500", High: "bg-orange-500", Medium: "bg-amber-500", Low: "bg-emerald-500" }[priority],
  }));
  const categoryCounts = Object.entries(
    databaseTickets.reduce((counts, ticket) => {
      const category = ticket.category || "GENERAL";
      counts[category] = (counts[category] || 0) + 1;
      return counts;
    }, {})
  ).sort((a, b) => b[1] - a[1]).slice(0, 6);

  return (
    <div className="h-screen bg-[#f7f9f8] text-slate-800 flex overflow-hidden">

      {/* Main navigation */}
      <aside className="w-[76px] bg-[#173b32] flex flex-col items-center py-5 gap-7 text-white shrink-0">
        <div className="w-11 h-11 rounded-xl bg-emerald-400 flex items-center justify-center">
          <MessageCircle size={25} />
        </div>

        <nav className="flex flex-col gap-4">
          {[LayoutDashboard, Inbox, Users, ChartNoAxesCombined].map(
            (Icon, index) => (
              <button
                key={index}
                title={
                  ["Dashboard", "Inbox", "Customers", "Analytics"][index]
                }
            onClick={() => {
  if (index === 0) {
    setActiveView("dashboard");
  } else if (index === 1) {
    setActiveView("inbox");
    setFilter("All");
  } else if (index === 2) {
    setActiveView("customers");
  } else if (index === 3) {
    setActiveView("analytics");
  }
}}
                className={`w-11 h-11 rounded-xl flex items-center justify-center transition ${
                  (index === 0 && activeView === "dashboard") ||
                  (index === 1 && activeView === "inbox")
                    ? "bg-white/15 text-emerald-300"
                    : "text-white/60 hover:bg-white/10"
                }`}
              >
                <Icon size={21} />
              </button>
            )
          )}

          <button
            onClick={() => {
              window.location.href = "/customer";
            }}
            title="Customer Chat"
            className="w-11 h-11 rounded-xl flex items-center justify-center text-white/60 hover:bg-white/10"
          >
            <MessageCircle size={21} />
          </button>
        </nav>

        <div className="mt-auto flex flex-col gap-5 items-center">
          <button
            title="Settings"
            onClick={() =>
              alert("Settings will be implemented in a later stage.")
            }
          >
            <Settings size={21} className="text-white/60" />
          </button>

          <div className="w-9 h-9 rounded-full bg-emerald-200 text-emerald-900 flex items-center justify-center font-bold text-sm">
            HA
          </div>
        </div>
      </aside>

      {activeView === "customers" ? (
  <section className="flex-1 p-8 overflow-y-auto bg-slate-50">
    <h1 className="text-2xl font-bold text-slate-800">Customers</h1>
    <p className="text-sm text-slate-500 mt-1">Manage your customer records</p>

    
<div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4 mt-6">
  {Array.from(
    new Map(
      chats.map((chat) => {
        const email = chat.customerEmail || chat.customer_email || "";
        const name = chat.customerName || chat.customer_name || chat.name || "Unknown Customer";
        const key = email.toLowerCase() || name.toLowerCase() + "-" + (chat.ticketId || chat.ticket_id || chat.id);
        return [key, chat];
      })
    ).values()
  ).map((customer) => {
    const name = customer.customerName || customer.customer_name || customer.name || "Unknown Customer";
    const email = customer.customerEmail || customer.customer_email || "Email not available";

    return (
      <div
        key={email + name}
        className="bg-white border border-slate-200 rounded-xl p-5 shadow-sm"
      >
        <div className="flex items-center gap-3">
          <div className="w-11 h-11 rounded-full bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold">
            {name.charAt(0).toUpperCase()}
          </div>
          <div>
            <h3 className="font-semibold text-slate-800">{name}</h3>
            <p className="text-sm text-slate-500">{email}</p>
          </div>
        </div>

        <div className="mt-4 pt-3 border-t border-slate-100 flex justify-between text-xs text-slate-500">
          <span>{customer.category || "General Support"}</span>
          <span>{customer.status || "Open"}</span>
        </div>
      </div>
    );
  })}
</div>

      
    
  </section>
) : activeView === "analytics" ? (
  <section className="flex-1 p-8 overflow-y-auto bg-slate-50">
    <h1 className="text-2xl font-bold text-slate-800">Analytics</h1>
    <p className="text-sm text-slate-500 mt-1">Overview of your support performance</p>

    <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4 mt-6">
      {[
        { label: "Total Tickets", value: chats.length },
        { label: "Open Tickets", value: chats.filter(c => c.status === "Open").length },
        { label: "Pending Tickets", value: chats.filter(c => c.status === "Pending").length },
        { label: "Resolved Tickets", value: chats.filter(c => c.status === "Resolved").length },
      ].map(item => (
        <div key={item.label} className="bg-white border rounded-xl p-5">
          <p className="text-sm text-slate-500">{item.label}</p>
          <h2 className="text-3xl font-bold text-slate-800 mt-2">{item.value}</h2>
        </div>
      ))}
    </div>

    <div className="bg-white border rounded-xl p-6 mt-6">
      <h2 className="font-semibold text-slate-800 mb-4">Ticket Priority</h2>
      {["Critical", "High", "Medium", "Low"].map(priority => (
        <div key={priority} className="flex justify-between py-3 border-b last:border-0">
          <span className="text-sm text-slate-600">{priority}</span>
          <span className="font-semibold text-slate-800">
            {chats.filter(c => c.priority === priority).length}
          </span>
        </div>
      ))}
    </div>
  </section>
) : activeView === "inbox" ? (
        <>
      {/* Conversation inbox */}
      <section className="w-[340px] bg-white border-r border-slate-200 flex flex-col shrink-0">
        <div className="px-5 pt-6 pb-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-xl font-bold tracking-tight">
                AuraDesk <span className="text-emerald-600">AI</span>
              </h1>
              <p className="text-xs text-slate-400 mt-1">
                Customer support workspace
              </p>
            </div>

            <button
              title="Create a customer ticket from the customer page"
              onClick={() => {
                window.location.href = "/customer";
              }}
              className="w-9 h-9 rounded-lg border border-slate-200 flex items-center justify-center hover:bg-slate-50"
            >
              <Plus size={18} />
            </button>
          </div>

          <div className="mt-6 flex items-center justify-between">
            <h2 className="font-semibold text-lg">Inbox</h2>

            <span className="text-xs bg-emerald-50 text-emerald-700 px-2.5 py-1 rounded-full font-semibold">
              {chats.length} tickets
            </span>
          </div>

          {connectionError && (
            <p className="text-xs text-red-600 mt-2">
              {connectionError}
            </p>
          )}

          <div className="mt-4 relative">
            <Search
              size={16}
              className="absolute left-3 top-3 text-slate-400"
            />

            <input
              value={search}
              onChange={(event) => setSearch(event.target.value)}
              placeholder="Search conversations..."
              className="w-full bg-slate-50 border border-slate-200 rounded-lg pl-9 pr-3 py-2.5 text-sm outline-none focus:border-emerald-500"
            />
          </div>

          <div className="flex gap-2 mt-4 flex-wrap">
            {["All", "Open", "Pending", "Answered"].map((item) => (
              <button
                key={item}
                onClick={() => setFilter(item)}
                className={`text-xs px-3 py-1.5 rounded-full font-medium ${
                  filter === item
                    ? "bg-[#173b32] text-white"
                    : "bg-slate-100 text-slate-500"
                }`}
              >
                {item}
              </button>
            ))}
          </div>
        </div>

        <div className="flex-1 overflow-y-auto">
          {filteredChats.length === 0 && (
            <p className="text-sm text-slate-400 text-center p-6">
              No conversations found.
            </p>
          )}

          {filteredChats.map((chat) => (
            <button
              key={chat.id}
              onClick={() => {
                setSelectedId(chat.id);
                setAnalysis(null);
              }}
              className={`w-full text-left px-4 py-4 border-b border-slate-100 transition ${
                selectedChat?.id === chat.id
                  ? "bg-emerald-50/70 border-l-[3px] border-l-emerald-600"
                  : "hover:bg-slate-50"
              }`}
            >
              <div className="flex gap-3">
                <div
                  className={`w-10 h-10 rounded-full flex items-center justify-center text-xs font-bold shrink-0 ${chat.color}`}
                >
                  {chat.initials}
                </div>

                <div className="flex-1 min-w-0">
                  <div className="flex justify-between items-center gap-2">
                    <p className="text-sm font-semibold truncate">
                      {chat.name}
                    </p>

                    <span className="text-[10px] text-slate-400 shrink-0">
                      {chat.time}
                    </span>
                  </div>

                  <p className="text-xs text-slate-400 mt-1 truncate">
                    {chat.message}
                  </p>

                  <div className="flex items-center gap-2 mt-2">
                    <span
                      className={`text-[10px] border rounded-full px-2 py-0.5 font-semibold ${
                        priorityStyle[chat.priority] ||
                        priorityStyle.Medium
                      }`}
                    >
                      {chat.priority}
                    </span>

                    <span className="text-[10px] text-slate-400">
                      {chat.category}
                    </span>
                  </div>
                </div>
              </div>
            </button>
          ))}
        </div>

        <div className="border-t border-slate-100 p-4 flex items-center gap-3">
          <div className="w-9 h-9 rounded-full bg-slate-100 flex items-center justify-center text-xs font-bold">
            HA
          </div>

          <div className="flex-1">
            <p className="text-sm font-semibold">Support Agent</p>
            <p className="text-xs text-slate-400">Online</p>
          </div>

          <MoreHorizontal size={19} className="text-slate-400" />
        </div>
      </section>

      {/* Chat window */}
      <main className="flex-1 flex flex-col min-w-0 bg-[#f8faf9]">
        {selectedChat ? (
          <>
            <header className="h-[76px] bg-white border-b border-slate-200 px-6 flex items-center justify-between">
              <div className="flex items-center gap-3">
                <div
                  className={`w-10 h-10 rounded-full flex items-center justify-center text-xs font-bold ${selectedChat.color}`}
                >
                  {selectedChat.initials}
                </div>

                <div>
                  <h2 className="font-semibold text-sm">
                    {selectedChat.name}
                  </h2>
                  <p className="text-xs text-emerald-600 mt-0.5">
                    Customer conversation
                  </p>
                </div>
              </div>

              <div className="flex gap-2 items-center">
                <div className="text-xs border border-slate-200 rounded-lg px-3 py-2 flex items-center gap-2">
                  <select
  value={selectedChat.status}
  onChange={(e) =>
    updateTicketStatus(selectedChat.ticketId, e.target.value)
  }
  className="text-xs border border-slate-200 rounded-lg px-3 py-2 bg-white text-slate-700 outline-none cursor-pointer"
>
  <option value="Open">Open</option>
  <option value="Pending">Pending</option>
  <option value="Answered">Answered</option>
  <option value="Resolved">Resolved</option>
</select>
                </div>

                <button
                  title="Refresh inbox"
                  onClick={loadTickets}
                  className="w-9 h-9 border border-slate-200 rounded-lg flex items-center justify-center hover:bg-slate-50"
                >
                  <MoreHorizontal size={18} />
                </button>
              </div>
            </header>

            <div className="flex-1 overflow-y-auto p-6 space-y-5">
              <div className="text-center">
                <span className="text-[10px] bg-white border border-slate-200 rounded-full px-3 py-1 text-slate-400">
                  TODAY · CUSTOMER SUPPORT
                </span>
              </div>

              {(selectedChat.messages || []).map((item, index) => (
                <div
                  key={index}
                  className={`flex ${
                    item.from === "agent"
                      ? "justify-end"
                      : "justify-start"
                  }`}
                >
                  <div
                    className={`max-w-[72%] rounded-2xl px-4 py-3 shadow-sm ${
                      item.from === "agent"
                        ? "bg-[#dff3e8] rounded-br-sm"
                        : "bg-white border border-slate-100 rounded-bl-sm"
                    }`}
                  >
                    <p className="text-sm leading-6">{item.text}</p>

                    <div className="flex justify-end mt-1">
                      <span className="text-[10px] text-slate-400">
                        {item.from === "agent" ? "You" : "Customer"} ·{" "}
                        {item.time || "Message"}
                      </span>

                      {item.from === "agent" && (
                        <CheckCheck
                          size={13}
                          className="ml-1 text-emerald-600"
                        />
                      )}
                    </div>
                  </div>
                </div>
              ))}

              <div className="flex justify-center">
                <span className="text-[10px] text-slate-400 bg-slate-100 px-3 py-1 rounded-full">
                  Conversation is being handled by Support Team
                </span>
              </div>
            </div>

            {/* Message composer */}
            <div className="bg-white border-t border-slate-200 p-4">
              <div className="border border-slate-200 rounded-xl p-3 focus-within:border-emerald-500">
                <textarea
                  value={message}
                  onChange={(event) => setMessage(event.target.value)}
                  onKeyDown={(event) => {
                    if (
                      event.key === "Enter" &&
                      !event.shiftKey &&
                      !event.nativeEvent.isComposing
                    ) {
                      event.preventDefault();
                      sendMessage();
                    }
                  }}
                  placeholder="Write a reply to your customer..."
                  rows={2}
                  className="w-full text-sm resize-none outline-none"
                />

                <div className="flex items-center justify-between mt-2">
                  <div className="flex gap-3 text-slate-400">
                    <Paperclip size={18} />
                    <Smile size={18} />

                    <button
                      onClick={analyzeTicket}
                      className="flex gap-1 items-center text-emerald-700 text-xs font-semibold"
                    >
                      <Sparkles size={15} /> AI Assistant
                    </button>
                  </div>

                  <button
                    onClick={sendMessage}
                    disabled={sending || !message.trim()}
                    className="bg-[#173b32] text-white rounded-lg px-4 py-2 flex items-center gap-2 text-xs font-semibold hover:bg-emerald-900 disabled:opacity-50"
                  >
                    {sending ? "Sending..." : "Send"}
                    <Send size={14} />
                  </button>
                </div>
              </div>

              <p className="text-[10px] text-slate-400 mt-2 text-center">
                Press Enter to send · Shift + Enter for a new line
              </p>
            </div>
          </>
        ) : (
          <div className="flex-1 flex items-center justify-center text-slate-400 text-sm">
            Select a conversation to get started.
          </div>
        )}
      </main>

      {/* AI insights panel */}
      <aside className="w-[290px] bg-white border-l border-slate-200 p-5 overflow-y-auto shrink-0">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 rounded-lg bg-emerald-50 text-emerald-700 flex items-center justify-center">
            <Sparkles size={17} />
          </div>

          <div>
            <h3 className="text-sm font-bold">AI Insights</h3>
            <p className="text-[10px] text-slate-400">
              Powered by AuraDesk AI
            </p>
          </div>
        </div>

        <div className="mt-7">
          <p className="text-xs font-semibold text-slate-500 uppercase tracking-wider">
            Ticket analysis
          </p>

          <div className="mt-3 border border-slate-200 rounded-xl p-4">
            <div className="flex justify-between items-center">
              <span className="text-xs text-slate-500">Priority</span>

              <span
                className={`text-[10px] px-2 py-1 rounded-full font-bold ${
                  priorityStyle[
                    analysis?.priority || selectedChat?.priority
                  ] || priorityStyle.Medium
                }`}
              >
                {analysis?.priority || selectedChat?.priority || "Unknown"}
              </span>
            </div>

            <div className="border-t border-slate-100 my-3" />

            <div className="flex justify-between">
              <span className="text-xs text-slate-500">Category</span>

              <span className="text-xs font-semibold">
                {analysis?.category || selectedChat?.category || "Unknown"}
              </span>
            </div>

            <button
              onClick={analyzeTicket}
              disabled={loading || !selectedChat}
              className="w-full mt-4 bg-[#173b32] text-white rounded-lg py-2.5 text-xs font-semibold flex items-center justify-center gap-2 disabled:opacity-50"
            >
              <Zap size={14} />
              {loading ? "Analyzing..." : "Analyze with AI"}
            </button>

            {analysis?.error && (
              <p className="text-xs text-red-600 mt-2">
                {analysis.error}
              </p>
            )}
          </div>
        </div>

        <div className="mt-7">
          <p className="text-xs font-semibold text-slate-500 uppercase tracking-wider">
            AI reply assistant
          </p>

          <div className="mt-3 border border-slate-200 rounded-xl p-3">
            <div className="flex items-center gap-2 text-emerald-700">
              <Bot size={16} />
              <span className="text-xs font-bold">
                Suggested response
              </span>
            </div>

            <textarea
              value={reply}
              onChange={(event) => setReply(event.target.value)}
              rows={6}
              className="w-full mt-3 text-xs leading-5 text-slate-600 resize-none outline-none"
            />

            <button
              onClick={() => {
                setMessage(reply);
              }}
              disabled={!selectedChat || !reply.trim()}
              className="w-full mt-2 border border-emerald-200 bg-emerald-50 text-emerald-800 rounded-lg py-2 text-xs font-semibold disabled:opacity-50"
            >
              Use this reply
            </button>

            <p className="text-[10px] text-slate-400 mt-2 text-center">
              Review before sending to customer
            </p>
          </div>
        </div>

        <div className="mt-7 border-t border-slate-100 pt-5">
          <p className="text-xs font-semibold text-slate-500 uppercase tracking-wider">
            Ticket information
          </p>

          <div className="mt-4 space-y-4">
            <div className="flex justify-between text-xs">
              <span className="text-slate-400">Ticket ID</span>

              <span className="font-semibold">
                {selectedChat
                  ? `#AD-${String(selectedChat.id).slice(-8)}`
                  : "—"}
              </span>
            </div>

            <div className="flex justify-between text-xs">
              <span className="text-slate-400">Status</span>
              <span className="font-semibold">
                {selectedChat?.status || "—"}
              </span>
            </div>

            <div className="flex justify-between text-xs">
              <span className="text-slate-400">Assigned to</span>
              <span className="font-semibold">Support Team</span>
            </div>
          </div>
        </div>
      </aside>
        </>
      ) : (
        <main className="flex-1 overflow-y-auto p-6 lg:p-9">
          <div className="max-w-6xl mx-auto">
            <div className="flex flex-wrap items-start justify-between gap-4 mb-8">
              <div>
                <p className="text-sm font-medium text-emerald-700">AuraDesk AI / Overview</p>
                <h1 className="text-3xl font-bold text-slate-800 mt-1">Dashboard</h1>
                <p className="text-sm text-slate-500 mt-2">Live overview of customer support tickets stored in PostgreSQL.</p>
              </div>
              <button onClick={loadTickets} className="px-4 py-2.5 rounded-lg bg-[#173b32] text-white text-sm font-semibold hover:bg-emerald-900">Refresh data</button>
            </div>

            {connectionError && <div className="mb-5 rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">{connectionError}</div>}

            <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-5 gap-4">
              {[
                { label: "Total tickets", value: dashboardCounts.total, color: "text-slate-800", mark: "All records" },
                { label: "Open", value: dashboardCounts.open, color: "text-blue-700", mark: "Needs attention" },
                { label: "Pending", value: dashboardCounts.pending, color: "text-amber-700", mark: "Awaiting action" },
                { label: "Answered", value: dashboardCounts.answered, color: "text-emerald-700", mark: "Agent replied" },
                { label: "Resolved", value: dashboardCounts.resolved, color: "text-violet-700", mark: "Completed" },
              ].map((item) => (
                <div key={item.label} className="bg-white border border-slate-200 rounded-2xl p-5 shadow-sm">
                  <p className="text-sm text-slate-500">{item.label}</p>
                  <p className={`text-3xl font-bold mt-3 ${item.color}`}>{item.value}</p>
                  <p className="text-xs text-slate-400 mt-2">{item.mark}</p>
                </div>
              ))}
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-5 mt-6">
              <section className="bg-white border border-slate-200 rounded-2xl p-6">
                <h2 className="font-bold text-slate-800">Tickets by priority</h2>
                <p className="text-xs text-slate-400 mt-1">Distribution of saved tickets</p>
                <div className="space-y-5 mt-6">
                  {priorityCounts.map((item) => (
                    <div key={item.label}>
                      <div className="flex justify-between text-sm mb-2"><span className="text-slate-600">{item.label}</span><span className="font-semibold text-slate-700">{item.count}</span></div>
                      <div className="h-2.5 bg-slate-100 rounded-full overflow-hidden"><div className={`h-full rounded-full ${item.color}`} style={{ width: `${dashboardCounts.total ? (item.count / dashboardCounts.total) * 100 : 0}%` }} /></div>
                    </div>
                  ))}
                </div>
              </section>

              <section className="bg-white border border-slate-200 rounded-2xl p-6">
                <h2 className="font-bold text-slate-800">Top ticket categories</h2>
                <p className="text-xs text-slate-400 mt-1">Most common categories in the database</p>
                {categoryCounts.length ? (
                  <div className="space-y-4 mt-6">
                    {categoryCounts.map(([category, count]) => (
                      <div key={category} className="flex items-center justify-between border-b border-slate-100 pb-3 last:border-0"><span className="text-sm text-slate-600">{category}</span><span className="text-sm font-bold text-slate-800">{count}</span></div>
                    ))}
                  </div>
                ) : <p className="text-sm text-slate-400 mt-6">No database tickets available yet.</p>}
              </section>
            </div>

            <section className="bg-white border border-slate-200 rounded-2xl p-6 mt-6">
              <div className="flex items-center justify-between gap-3 mb-4"><div><h2 className="font-bold text-slate-800">Recent tickets</h2><p className="text-xs text-slate-400 mt-1">Latest tickets from PostgreSQL</p></div><button onClick={() => { setActiveView("inbox"); setFilter("All"); }} className="text-sm font-semibold text-emerald-700 hover:text-emerald-900">Open inbox →</button></div>
              {databaseTickets.length ? (
                <div className="overflow-x-auto"><table className="w-full text-sm text-left"><thead><tr className="text-xs uppercase tracking-wide text-slate-400 border-b border-slate-100"><th className="py-3 pr-4">Customer</th><th className="py-3 pr-4">Category</th><th className="py-3 pr-4">Priority</th><th className="py-3">Status</th></tr></thead><tbody>{databaseTickets.slice(0, 8).map((ticket) => <tr key={ticket.ticketId} className="border-b border-slate-50 last:border-0"><td className="py-3 pr-4 font-semibold text-slate-700">{ticket.name}</td><td className="py-3 pr-4 text-slate-500">{ticket.category}</td><td className="py-3 pr-4"><span className={`inline-flex rounded-full px-2.5 py-1 text-xs font-semibold ${priorityStyle[ticket.priority] || priorityStyle.Medium}`}>{ticket.priority}</span></td><td className="py-3 text-slate-600">{ticket.status}</td></tr>)}</tbody></table></div>
              ) : <p className="text-sm text-slate-400 py-6 text-center">No saved tickets found. Create a customer ticket to populate the dashboard.</p>}
            </section>
          </div>
        </main>
      )}
         {/* Floating customer chat widget */}
    <CustomerChatWidget />
    </div>
  );
}
