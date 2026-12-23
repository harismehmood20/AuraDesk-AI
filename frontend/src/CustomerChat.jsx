
import { useState, useEffect, useRef } from "react";
import { MessageCircle, Headset, Sparkles, Send, ArrowLeft } from "lucide-react";

const API = "http://127.0.0.1:8000";

function CustomerChat() {
  const [customerName, setCustomerName] = useState("");
  const [customerEmail, setCustomerEmail] = useState("");
  const [message, setMessage] = useState("");
  const [ticket, setTicket] = useState(null);
  const [messages, setMessages] = useState([]);
  const [reply, setReply] = useState("");
  const [loading, setLoading] = useState(false);
  const [sending, setSending] = useState(false);
  const [error, setError] = useState("");

  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);


useEffect(() => {
  const params = new URLSearchParams(window.location.search);

 const ticketId = params.get("ticket_id");
  if (ticketId) {
    loadConversation(ticketId);
  }
}, []);


  async function loadConversation(ticketId) {
  try {
    const response = await fetch(`${API}/tickets/${ticketId}`);

    if (!response.ok) {
      throw new Error("Could not load conversation.");
    }

    const data = await response.json();

    if (data.error) {
      throw new Error(data.error);
    }

    setTicket(data);
    setMessages(data.messages || []);
    setCustomerName(data.customer_name || "");
    setCustomerEmail(data.customer_email || "");

    localStorage.setItem("auradesk_ticket_id", ticketId);
  } catch (err) {
    console.error("Conversation loading error:", err);
    setError(err.message);
  }
}

  useEffect(() => {
    if (!ticket?.ticket_id) return;

    const interval = setInterval(() => {
      loadConversation(ticket.ticket_id);
    }, 3000);

    return () => clearInterval(interval);
  }, [ticket?.ticket_id]);

  async function startChat(e) {
    e.preventDefault();

    if (!customerName.trim() || !customerEmail.trim() || !message.trim()) {
      setError("Please complete all fields.");
      return;
    }

    setLoading(true);
    setError("");

    try {
      const response = await fetch(`${API}/tickets`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          customer_name: customerName.trim(),
          customer_email: customerEmail.trim(),
          message: message.trim(),
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not create ticket.");
      }

     const createdTicket = data.ticket || data;

if (!createdTicket.ticket_id) {
  throw new Error("Ticket was created, but no ticket ID was returned.");
}

// Save the ticket ID for future visits.
localStorage.setItem(
  "auradesk_ticket_id",
  createdTicket.ticket_id
);

// Add the ticket ID to the customer page URL.
window.history.replaceState(
  {},
  "",
  `/customer?ticket_id=${encodeURIComponent(createdTicket.ticket_id)}`
);

setTicket(createdTicket);
await loadConversation(createdTicket.ticket_id);
setMessage("");
    } catch (err) {
      setError(err.message || "Something went wrong.");
    } finally {
      setLoading(false);
    }
  }

  async function sendMessage(e) {
    e.preventDefault();

    if (!reply.trim() || !ticket?.ticket_id || sending) return;

    setSending(true);
    setError("");

    try {
      const response = await fetch(
        `${API}/tickets/${ticket.ticket_id}/customer-messages`,
        {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ message: reply.trim() }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not send message.");
      }

      setReply("");
      await loadConversation(ticket.ticket_id);
    } catch (err) {
      setError(err.message || "Message could not be sent.");
    } finally {
      setSending(false);
    }
  }

  const isCustomer = (sender) =>
    String(sender).toLowerCase() === "customer";

  return (
    <div className="min-h-screen bg-[#f3f8f6] px-3 py-5 sm:px-6 sm:py-7 lg:px-8">

      {/* Header */}
      <header className="mx-auto mb-6 flex max-w-6xl items-center justify-between gap-4">
        <div className="flex items-center gap-4">
          <div className="flex h-16 w-16 items-center justify-center rounded-2xl bg-[#104536] text-white shadow-lg">
            <MessageCircle size={34} />
          </div>

          <div>
            <h1 className="text-2xl font-bold tracking-tight text-slate-900">
              AuraDesk <span className="text-emerald-600">AI</span>
            </h1>
            <p className="text-slate-500">Customer Support Center</p>
          </div>
        </div>

        <div className="hidden items-center gap-2 rounded-full border border-emerald-100 bg-white px-5 py-3 text-emerald-800 sm:flex">
          <span className="h-2.5 w-2.5 rounded-full bg-emerald-500" />
          Support available
        </div>
      </header>

      {/* Main card */}
      <main className="mx-auto grid w-full max-w-6xl overflow-hidden rounded-3xl bg-white shadow-lg shadow-slate-200/50 lg:min-h-[620px] lg:grid-cols-[0.9fr_1.1fr]">

        {/* Left branding panel */}
        <section className="relative flex min-h-[340px] flex-col justify-between overflow-hidden bg-[#104536] p-7 text-white sm:p-10 lg:min-h-[620px] lg:p-10 xl:p-12">

          <div className="pointer-events-none absolute -right-20 -top-20 h-72 w-72 rounded-full bg-emerald-500/10" />
          <div className="pointer-events-none absolute -bottom-28 -left-20 h-64 w-64 rounded-full bg-emerald-500/10" />

          <div className="relative z-10 flex h-20 w-20 items-center justify-center rounded-3xl bg-white/10">
            <Headset size={40} />
          </div>

          <div className="relative z-10 my-10">
            <p className="mb-5 text-sm font-bold tracking-[0.25em] text-emerald-300">
              WE'RE HERE TO HELP
            </p>

            <h2 className="max-w-md text-3xl font-bold leading-tight sm:text-4xl xl:text-[42px]">
              {ticket
                ? "We're here for you."
                : "How can we make your day better?"}
            </h2>

            <p className="mt-5 max-w-md text-base leading-8 text-emerald-100/80">
              {ticket
                ? "Continue your conversation with our support team. Your messages and replies will stay together in one place."
                : "Tell us what you need help with. Our support team will review your request and get back to you."}
            </p>
          </div>

          <div className="relative z-10 flex items-center gap-4">
            <div className="flex h-14 w-14 items-center justify-center rounded-2xl bg-white/10">
              <Sparkles size={28} />
            </div>
            <div>
              <p className="font-bold text-lg">AI-powered support</p>
              <p className="text-emerald-100/70">
                Intelligent ticket analysis
              </p>
            </div>
          </div>
        </section>

        {/* Right content panel */}
        <section className="flex min-w-0 flex-col bg-white p-6 sm:p-8 lg:p-10 xl:p-12">

          {!ticket ? (
            <>
            <div className="mb-7">
                <h2 className="text-3xl font-bold text-slate-900">
                  Start a conversation
                </h2>
                <p className="mt-4 text-lg text-slate-500">
                  Enter your details and describe how we can assist you.
                </p>
              </div>

              <form onSubmit={startChat} className="space-y-5">

                <div>
                  <label className="mb-3 block font-semibold text-slate-700">
                    Full name
                  </label>
                  <input
                    required
                    value={customerName}
                    onChange={(e) => setCustomerName(e.target.value)}
                    placeholder="e.g. Haris Mehmood"
                    className="w-full rounded-xl border border-slate-200 bg-slate-50/70 px-5 py-4 text-base outline-none transition focus:border-emerald-500 focus:bg-white focus:ring-4 focus:ring-emerald-100"
                  />
                </div>

                <div>
                  <label className="mb-3 block font-semibold text-slate-700">
                    Email address
                  </label>
                  <input
                    required
                    type="email"
                    value={customerEmail}
                    onChange={(e) => setCustomerEmail(e.target.value)}
                    placeholder="you@example.com"
                    className="w-full rounded-2xl border border-slate-200 bg-slate-50/70 px-6 py-5 text-base outline-none transition focus:border-emerald-500 focus:bg-white focus:ring-4 focus:ring-emerald-100"
                  />
                </div>

                <div>
                  <div className="mb-3 flex justify-between gap-3">
                    <label className="font-semibold text-slate-700">
                      How can we help?
                    </label>
                    <span className="text-sm text-slate-400">
                      Your message
                    </span>
                  </div>

                  <textarea
                    required
                    rows={5}
                    value={message}
                    onChange={(e) => setMessage(e.target.value)}
                    placeholder="Describe your issue or question..."
                    className="w-full resize-y rounded-xl border border-slate-200 bg-slate-50/70 px-5 py-4 text-base outline-none transition focus:border-emerald-500 focus:ring-4 focus:ring-emerald-500/10"
                  />
                </div>

                {error && (
                  <p className="rounded-xl bg-red-50 p-3 text-sm text-red-600">
                    {error}
                  </p>
                )}

                <button
                  type="submit"
                  disabled={loading}
                  className="flex w-full items-center justify-center gap-3 rounded-2xl bg-[#104536] px-6 py-5 font-semibold text-white shadow-lg shadow-emerald-950/10 transition hover:bg-[#0b392c] disabled:cursor-not-allowed disabled:opacity-50"
                >
                  {loading ? "Creating your ticket..." : "Start Chat"}
                  <Send size={19} />
                </button>

                <p className="text-center text-sm text-slate-400">
                  Your information will be used to manage your support request.
                </p>
              </form>
            </>
          ) : (
            <>
              {/* Active conversation heading */}
              <div className="mb-6 border-b border-slate-100 pb-5">
                <h2 className="text-2xl font-bold text-slate-900">
                  Your conversation
                </h2>
                <p className="mt-2 break-all text-sm text-slate-500">
                  Ticket ID: {ticket.ticket_id}
                </p>

                <div className="mt-4 flex flex-wrap gap-2 text-sm">
                  <span className="rounded-full bg-emerald-50 px-4 py-2 font-medium text-emerald-800">
                    {ticket.status || "Open"}
                  </span>
                  <span className="rounded-full bg-slate-100 px-4 py-2 text-slate-600">
                    {ticket.category}
                  </span>
                  <span className="rounded-full bg-slate-100 px-4 py-2 text-slate-600">
                    {ticket.priority}
                  </span>
                </div>
              </div>

              {/* Message history */}
              <div className="min-h-[280px] flex-1 space-y-5 overflow-y-auto rounded-2xl bg-[#f7faf9] p-4 sm:p-6">
                {messages.map((item, index) => (
                  <div
                    key={item.id || index}
                    className={`flex ${
                      isCustomer(item.sender)
                        ? "justify-end"
                        : "justify-start"
                    }`}
                  >
                    <div
                      className={`max-w-[88%] rounded-2xl px-5 py-4 ${
                        isCustomer(item.sender)
                          ? "rounded-br-md bg-[#dff4e9] text-slate-800"
                          : "rounded-bl-md border border-slate-100 bg-white text-slate-800 shadow-sm"
                      }`}
                    >
                      <p className="mb-2 text-xs font-bold text-slate-500">
                        {isCustomer(item.sender) ? "You" : "Support Team"}
                      </p>
                      <p className="whitespace-pre-wrap break-words leading-7">
                        {item.message}
                      </p>
                    </div>
                  </div>
                ))}

                {messages.length === 0 && (
                  <p className="py-10 text-center text-slate-400">
                    Loading your conversation...
                  </p>
                )}

                <div ref={bottomRef} />
              </div>

              {/* Follow-up message input */}
              <form onSubmit={sendMessage} className="mt-5">
                {error && (
                  <p className="mb-3 text-sm text-red-600">{error}</p>
                )}

                <div className="flex items-center gap-3 rounded-2xl border border-slate-200 bg-white p-3 transition focus-within:border-emerald-500 focus-within:ring-4 focus-within:ring-emerald-50">
                  <input
                    value={reply}
                    onChange={(e) => setReply(e.target.value)}
                    placeholder="Write your message..."
                    className="min-w-0 flex-1 bg-transparent px-3 py-3 outline-none"
                  />
                  <button
                    type="submit"
                    disabled={sending || !reply.trim()}
                    className="flex shrink-0 items-center gap-2 rounded-xl bg-[#104536] px-5 py-3 font-semibold text-white transition hover:bg-[#0b392c] disabled:opacity-50"
                  >
                    <span className="hidden sm:inline">
                      {sending ? "Sending..." : "Send"}
                    </span>
                    <Send size={18} />
                  </button>
                </div>

                <p className="mt-4 text-center text-xs text-slate-400">
                  Our support team will respond in this conversation.
                </p>
              </form>
            </>
          )}
        </section>
      </main>

      <footer className="mx-auto mt-8 max-w-7xl text-center text-sm text-slate-400">
        Powered by AuraDesk AI · Intelligent Customer Support
      </footer>
    </div>
  );
}

export default CustomerChat;
