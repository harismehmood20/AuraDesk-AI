import { useState, useEffect, useRef } from "react";
import {
  MessageCircle,
  X,
  Send,
  Headset,
  Plus,
  ArrowLeft,
} from "lucide-react";

const API = "http://127.0.0.1:8000";
const STORAGE_KEY = "auradesk_ticket_id";

export default function CustomerChatWidget() {
  const [isOpen, setIsOpen] = useState(false);
  const [ticket, setTicket] = useState(null);
  const [messages, setMessages] = useState([]);
  const [customerName, setCustomerName] = useState("");
  const [customerEmail, setCustomerEmail] = useState("");
  const [message, setMessage] = useState("");
  const [reply, setReply] = useState("");
  const [loading, setLoading] = useState(false);
  const [sending, setSending] = useState(false);
  const [error, setError] = useState("");

  const bottomRef = useRef(null);

  async function loadConversation(ticketId) {
    try {
      const response = await fetch(`${API}/tickets/${ticketId}`);

      if (!response.ok) {
        throw new Error("Could not load conversation.");
      }

      const data = await response.json();

      if (data.error) throw new Error(data.error);

      setTicket(data);
      setMessages(data.messages || []);
      setCustomerName(data.customer_name || "");
      setCustomerEmail(data.customer_email || "");
    } catch (err) {
      console.error(err);
      localStorage.removeItem(STORAGE_KEY);
      setTicket(null);
      setMessages([]);
      setError("Could not restore your conversation. Please start again.");
    }
  }

  // Restore the customer's previous conversation.
  useEffect(() => {
    const savedTicketId = localStorage.getItem(STORAGE_KEY);

    if (savedTicketId) {
      loadConversation(savedTicketId);
    }
  }, []);

  // Receive new messages and agent replies.
  useEffect(() => {
    if (!ticket?.ticket_id) return;

    const interval = setInterval(() => {
      loadConversation(ticket.ticket_id);
    }, 3000);

    return () => clearInterval(interval);
  }, [ticket?.ticket_id]);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, isOpen]);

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
        throw new Error(data.detail || "Could not create conversation.");
      }

      const createdTicket = data.ticket || data;

      if (!createdTicket.ticket_id) {
        throw new Error("No ticket ID was returned.");
      }

      localStorage.setItem(STORAGE_KEY, createdTicket.ticket_id);

      setMessage("");
      await loadConversation(createdTicket.ticket_id);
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

  function startNewConversation() {
    localStorage.removeItem(STORAGE_KEY);
    setTicket(null);
    setMessages([]);
    setCustomerName("");
    setCustomerEmail("");
    setMessage("");
    setReply("");
    setError("");
  }

  return (
    <>
      {/* Floating chat button */}
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="fixed bottom-6 right-6 z-50 w-14 h-14 rounded-full bg-[#173b32] text-white shadow-xl flex items-center justify-center hover:bg-emerald-900 transition"
        title="Contact Support"
      >
        {isOpen ? <X size={25} /> : <MessageCircle size={25} />}
      </button>

      {/* Chat window */}
      {isOpen && (
        <div className="fixed bottom-24 right-6 z-50 w-[360px] max-w-[calc(100vw-32px)] h-[520px] max-h-[75vh] bg-white rounded-2xl shadow-2xl border border-slate-200 flex flex-col overflow-hidden">

          {/* Header */}
          <div className="bg-[#173b32] text-white p-4 flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 rounded-full bg-emerald-400 flex items-center justify-center">
                <Headset size={21} />
              </div>

              <div>
                <h3 className="font-semibold text-sm">
                  AuraDesk Support
                </h3>
                <p className="text-xs text-emerald-200">
                  We're here to help
                </p>
              </div>
            </div>

            <button
              onClick={() => setIsOpen(false)}
              className="hover:bg-white/10 rounded-lg p-2"
            >
              <X size={19} />
            </button>
          </div>

          {/* Conversation */}
          <div className="flex-1 overflow-y-auto p-4 bg-[#f7faf8]">

            {!ticket ? (
              <form onSubmit={startChat} className="space-y-4">
                <div>
                  <h3 className="font-semibold text-slate-800">
                    Start a conversation
                  </h3>
                  <p className="text-xs text-slate-500 mt-1">
                    Tell us how we can help you.
                  </p>
                </div>

                <input
                  value={customerName}
                  onChange={(e) => setCustomerName(e.target.value)}
                  placeholder="Your name"
                  className="w-full border rounded-lg p-3 text-sm outline-none focus:border-emerald-500"
                  required
                />

                <input
                  type="email"
                  value={customerEmail}
                  onChange={(e) => setCustomerEmail(e.target.value)}
                  placeholder="Your email"
                  className="w-full border rounded-lg p-3 text-sm outline-none focus:border-emerald-500"
                  required
                />

                <textarea
                  value={message}
                  onChange={(e) => setMessage(e.target.value)}
                  placeholder="How can we help you?"
                  rows={4}
                  className="w-full border rounded-lg p-3 text-sm outline-none resize-none focus:border-emerald-500"
                  required
                />

                {error && (
                  <p className="text-xs text-red-600">{error}</p>
                )}

                <button
                  type="submit"
                  disabled={loading}
                  className="w-full bg-[#173b32] text-white rounded-lg py-3 text-sm font-semibold disabled:opacity-50"
                >
                  {loading ? "Starting..." : "Start Chat"}
                </button>
              </form>
            ) : (
              <>
                <div className="flex items-center justify-between mb-4">
                  <div>
                    <p className="text-sm font-semibold text-slate-800">
                      Hello, {customerName}
                    </p>
                    <p className="text-xs text-slate-500">
                      Our support team will respond here.
                    </p>
                  </div>

                  <button
                    onClick={startNewConversation}
                    title="Start a new conversation"
                    className="text-xs text-emerald-700 flex items-center gap-1"
                  >
                    <Plus size={15} /> New
                  </button>
                </div>

                <div className="space-y-3">
                  {messages.map((item, index) => {
                    const isCustomer =
                      String(item.sender || item.from).toLowerCase() ===
                      "customer";

                    return (
                      <div
                        key={item.id || index}
                        className={`flex ${
                          isCustomer ? "justify-end" : "justify-start"
                        }`}
                      >
                        <div
                          className={`max-w-[85%] rounded-xl px-3 py-2 ${
                            isCustomer
                              ? "bg-[#dff3e8] text-slate-800"
                              : "bg-white border text-slate-700"
                          }`}
                        >
                          <p className="text-sm leading-5">
                            {item.message || item.text}
                          </p>

                          <p className="text-[10px] text-slate-400 mt-1">
                            {isCustomer ? "You" : "Support Team"}
                          </p>
                        </div>
                      </div>
                    );
                  })}
                </div>

                <div ref={bottomRef} />
              </>
            )}
          </div>

          {/* Message input */}
          {ticket && (
            <form
              onSubmit={sendMessage}
              className="border-t bg-white p-3"
            >
              {error && (
                <p className="text-xs text-red-600 mb-2">{error}</p>
              )}

              <div className="flex gap-2">
                <input
                  value={reply}
                  onChange={(e) => setReply(e.target.value)}
                  placeholder="Write a message..."
                  className="flex-1 min-w-0 border rounded-lg px-3 py-2 text-sm outline-none focus:border-emerald-500"
                />

                <button
                  type="submit"
                  disabled={sending || !reply.trim()}
                  className="bg-[#173b32] text-white rounded-lg px-3 disabled:opacity-50"
                >
                  <Send size={17} />
                </button>
              </div>
            </form>
          )}
        </div>
      )}
    </>
  );
}