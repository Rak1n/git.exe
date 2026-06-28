import tkinter as tk
import customtkinter
from PIL import Image, ImageTk
import pywinstyles

customtkinter.set_appearance_mode("System")
customtkinter.set_default_color_theme("blue")

# ── Colour palette ──────────────────────────────────────────────
RED    = "#cc3628"
NAVY   = "#153c7d"
CREAM  = "#f5f0e8"
DARK   = "#1a1a1a"
WHITE  = "#ffffff"
CARD   = "#ffffff"
SHADOW = "#e0d8cc"

# ── Menu data ────────────────────────────────────────────────────
MENU_DATA = {
    "Pita": [
        {"name": "Teriyaki Chicken Pita",  "desc": "Shredded chicken, fresh veggies, cheese & teriyaki sauce", "price": "$6.50"},
        {"name": "Plain Pita",             "desc": "Fresh pita bread, lightly toasted",                         "price": "$2.00"},
        {"name": "Veggie Pita",            "desc": "Mixed roasted vegetables with hummus",                      "price": "$5.50"},
    ],
    "Mains": [
        {"name": "Chicken Burger",         "desc": "Crispy chicken fillet, lettuce, tomato & mayo",            "price": "$7.00"},
        {"name": "Beef Burger",            "desc": "Beef patty, cheese, pickles & special sauce",              "price": "$7.50"},
        {"name": "Fish & Chips",           "desc": "Battered fish fillet with a side of chips",                "price": "$8.00"},
    ],
    "Sides": [
        {"name": "Chips",                  "desc": "Golden crispy fries, lightly salted",                      "price": "$3.00"},
        {"name": "Wedges",                 "desc": "Seasoned potato wedges with sour cream",                   "price": "$3.50"},
        {"name": "Side Salad",             "desc": "Fresh garden salad with vinaigrette",                      "price": "$2.50"},
    ],
    "Specials": [
        {"name": "Monday Special",         "desc": "Teriyaki bowl with rice & steamed broccoli",               "price": "$5.00"},
        {"name": "Deal of the Day",        "desc": "Main + side + drink combo",                                "price": "$9.00"},
        {"name": "Chef's Surprise",        "desc": "Ask at the counter — changes daily!",                      "price": "$6.00"},
    ],
}


class CanteenApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MRG Canteen")
        self.root.geometry("1280x800")
        self.root.minsize(900, 600)
        self.root.configure(bg=DARK)

        self.order_items = []
        self.active_category = None

        self._build_layout()

    # ── Layout skeleton ──────────────────────────────────────────
    def _build_layout(self):
        # Top nav bar
        self.navbar = tk.Frame(self.root, bg=NAVY, height=64)
        self.navbar.pack(side="top", fill="x")
        self.navbar.pack_propagate(False)

        tk.Label(
            self.navbar, text="🦅  MRG Canteen",
            font=("Arial", 22, "bold"), fg=WHITE, bg=NAVY
        ).pack(side="left", padx=24, pady=12)

        self.order_btn = tk.Button(
            self.navbar, text="🛒  View Order (0)",
            font=("Arial", 12, "bold"), fg=WHITE, bg=RED,
            activebackground="#a82c1e", activeforeground=WHITE,
            relief="flat", padx=16, pady=6, cursor="hand2",
            command=self._toggle_order_panel
        )
        self.order_btn.pack(side="right", padx=20, pady=12)

        # Body: sidebar + content
        self.body = tk.Frame(self.root, bg=DARK)
        self.body.pack(side="top", fill="both", expand=True)

        self._build_sidebar()
        self._build_content_area()
        self._build_order_panel()

        # Show welcome on startup
        self._show_welcome()

    # ── Sidebar ──────────────────────────────────────────────────
    def _build_sidebar(self):
        self.sidebar = tk.Frame(self.body, bg=RED, width=220)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar, text="Mount Roskill\nGrammar",
            font=("Arial", 13, "bold"), fg=WHITE, bg=RED,
            justify="center"
        ).pack(pady=(28, 4))

        tk.Label(
            self.sidebar, text="Est. 1953",
            font=("Arial", 9), fg="#f0b8b1", bg=RED
        ).pack(pady=(0, 24))

        tk.Frame(self.sidebar, bg="#a82c1e", height=1).pack(fill="x", padx=20, pady=(0, 20))

        # Nav buttons
        self.nav_buttons = {}
        categories = [("🏠  Home", None), ("🫓  Pita", "Pita"),
                      ("🍔  Mains", "Mains"), ("🍟  Sides", "Sides"),
                      ("⭐  Specials", "Specials")]

        for label, key in categories:
            btn = tk.Button(
                self.sidebar, text=label,
                font=("Arial", 12), fg=WHITE, bg=RED,
                activebackground="#a82c1e", activeforeground=WHITE,
                relief="flat", anchor="w", padx=20, pady=10,
                cursor="hand2",
                command=lambda k=key: self._show_category(k)
            )
            btn.pack(fill="x", padx=8, pady=2)
            self.nav_buttons[key] = btn

        # Bottom info
        tk.Frame(self.sidebar, bg="#a82c1e", height=1).pack(fill="x", padx=20, side="bottom", pady=(0, 60))
        tk.Label(
            self.sidebar,
            text="Open Mon–Fri\n8:00am – 1:30pm",
            font=("Arial", 9), fg="#f0b8b1", bg=RED, justify="center"
        ).pack(side="bottom", pady=(0, 10))

    # ── Scrollable content area ──────────────────────────────────
    def _build_content_area(self):
        self.content_outer = tk.Frame(self.body, bg=CREAM)
        self.content_outer.pack(side="left", fill="both", expand=True)

        # Canvas + scrollbar for vertical scroll
        self.canvas = tk.Canvas(self.content_outer, bg=CREAM, highlightthickness=0)
        self.scrollbar = tk.Scrollbar(
            self.content_outer, orient="vertical", command=self.canvas.yview
        )
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        # Inner frame that holds all cards
        self.inner_frame = tk.Frame(self.canvas, bg=CREAM)
        self.canvas_window = self.canvas.create_window(
            (0, 0), window=self.inner_frame, anchor="nw"
        )

        # Update scrollregion whenever inner_frame changes size
        self.inner_frame.bind("<Configure>", self._on_frame_configure)
        self.canvas.bind("<Configure>", self._on_canvas_configure)

        # Mouse-wheel scrolling
        self.canvas.bind_all("<MouseWheel>",      self._on_mousewheel)        # Windows
        self.canvas.bind_all("<Button-4>",         self._on_mousewheel_linux)  # Linux up
        self.canvas.bind_all("<Button-5>",         self._on_mousewheel_linux)  # Linux down

    def _on_frame_configure(self, event=None):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_configure(self, event):
        # Make inner frame fill the canvas width
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _on_mousewheel_linux(self, event):
        if event.num == 4:
            self.canvas.yview_scroll(-1, "units")
        elif event.num == 5:
            self.canvas.yview_scroll(1, "units")

    # ── Order slide-in panel ─────────────────────────────────────
    def _build_order_panel(self):
        self.order_panel = tk.Frame(self.body, bg=NAVY, width=300)
        # Not packed yet — toggled in/out

        tk.Label(
            self.order_panel, text="Your Order",
            font=("Arial", 16, "bold"), fg=WHITE, bg=NAVY
        ).pack(pady=(20, 10), padx=20, anchor="w")

        tk.Frame(self.order_panel, bg=WHITE, height=1).pack(fill="x", padx=20)

        self.order_list_frame = tk.Frame(self.order_panel, bg=NAVY)
        self.order_list_frame.pack(fill="both", expand=True, padx=20, pady=10)

        self.order_total_label = tk.Label(
            self.order_panel, text="Total: $0.00",
            font=("Arial", 14, "bold"), fg=WHITE, bg=NAVY
        )
        self.order_total_label.pack(side="bottom", pady=10)

        tk.Button(
            self.order_panel, text="Place Order",
            font=("Arial", 13, "bold"), fg=WHITE, bg=RED,
            activebackground="#a82c1e", relief="flat",
            padx=16, pady=10, cursor="hand2",
            command=self._place_order
        ).pack(side="bottom", fill="x", padx=20, pady=(0, 10))

        tk.Button(
            self.order_panel, text="Clear Order",
            font=("Arial", 10), fg="#aaaaaa", bg=NAVY,
            activebackground=NAVY, relief="flat", cursor="hand2",
            command=self._clear_order
        ).pack(side="bottom", pady=(0, 4))

        self.order_panel_visible = False

    def _toggle_order_panel(self):
        if self.order_panel_visible:
            self.order_panel.pack_forget()
            self.order_panel_visible = False
        else:
            self.order_panel.pack(side="right", fill="y")
            self.order_panel_visible = True

    # ── Content: welcome screen ──────────────────────────────────
    def _show_welcome(self):
        self._clear_inner()
        self._set_active_nav(None)

        hero = tk.Frame(self.inner_frame, bg=RED)
        hero.pack(fill="x")

        tk.Label(
            hero, text="Welcome to MRG Canteen",
            font=("Arial", 28, "bold"), fg=WHITE, bg=RED
        ).pack(pady=(48, 8), padx=40)

        tk.Label(
            hero,
            text="Mount Roskill Grammar School  ·  Est. 1953\n"
                 "Serving fresh, affordable food every school day.",
            font=("Arial", 13), fg="#f0b8b1", bg=RED, justify="center"
        ).pack(pady=(0, 48))

        # Quick-access cards row
        tk.Label(
            self.inner_frame, text="Browse the menu",
            font=("Arial", 16, "bold"), fg=DARK, bg=CREAM
        ).pack(anchor="w", padx=40, pady=(32, 8))

        row = tk.Frame(self.inner_frame, bg=CREAM)
        row.pack(fill="x", padx=32)

        quick = [("🫓 Pita", "Pita"), ("🍔 Mains", "Mains"),
                 ("🍟 Sides", "Sides"), ("⭐ Specials", "Specials")]
        for label, key in quick:
            btn = tk.Button(
                row, text=label,
                font=("Arial", 14, "bold"), fg=WHITE, bg=NAVY,
                activebackground=RED, activeforeground=WHITE,
                relief="flat", padx=24, pady=18, cursor="hand2",
                command=lambda k=key: self._show_category(k)
            )
            btn.pack(side="left", padx=8, pady=8)

    # ── Content: food cards ──────────────────────────────────────
    def _show_category(self, key):
        if key is None:
            self._show_welcome()
            return

        self._clear_inner()
        self._set_active_nav(key)

        # Section heading
        heading_frame = tk.Frame(self.inner_frame, bg=RED)
        heading_frame.pack(fill="x")
        tk.Label(
            heading_frame, text=key,
            font=("Arial", 24, "bold"), fg=WHITE, bg=RED
        ).pack(anchor="w", padx=40, pady=24)

        # Cards
        items = MENU_DATA.get(key, [])
        for item in items:
            self._make_card(item)

        # Padding at bottom so last card isn't flush
        tk.Frame(self.inner_frame, bg=CREAM, height=40).pack()

        # Scroll back to top when switching categories
        self.canvas.yview_moveto(0)

    def _make_card(self, item):
        card = tk.Frame(
            self.inner_frame, bg=CARD,
            highlightbackground=SHADOW,
            highlightthickness=1,
            padx=24, pady=18
        )
        card.pack(fill="x", padx=40, pady=10)

        # Left: text info
        info = tk.Frame(card, bg=CARD)
        info.pack(side="left", fill="both", expand=True)

        tk.Label(
            info, text=item["name"],
            font=("Arial", 14, "bold"), fg=DARK, bg=CARD, anchor="w"
        ).pack(anchor="w")

        tk.Label(
            info, text=item["desc"],
            font=("Arial", 11), fg="#666666", bg=CARD, anchor="w",
            wraplength=600, justify="left"
        ).pack(anchor="w", pady=(4, 0))

        # Right: price + add button
        right = tk.Frame(card, bg=CARD)
        right.pack(side="right", padx=(20, 0))

        tk.Label(
            right, text=item["price"],
            font=("Arial", 16, "bold"), fg=RED, bg=CARD
        ).pack(anchor="e")

        tk.Button(
            right, text="+ Add",
            font=("Arial", 11, "bold"), fg=WHITE, bg=NAVY,
            activebackground=RED, activeforeground=WHITE,
            relief="flat", padx=14, pady=6, cursor="hand2",
            command=lambda i=item: self._add_to_order(i)
        ).pack(anchor="e", pady=(8, 0))

    # ── Order management ─────────────────────────────────────────
    def _add_to_order(self, item):
        self.order_items.append(item)
        self._refresh_order_panel()

        # Open panel if closed
        if not self.order_panel_visible:
            self._toggle_order_panel()

    def _refresh_order_panel(self):
        for widget in self.order_list_frame.winfo_children():
            widget.destroy()

        total = 0.0
        for item in self.order_items:
            row = tk.Frame(self.order_list_frame, bg=NAVY)
            row.pack(fill="x", pady=2)
            tk.Label(
                row, text=item["name"],
                font=("Arial", 10), fg=WHITE, bg=NAVY, anchor="w"
            ).pack(side="left")
            price_val = float(item["price"].replace("$", ""))
            total += price_val
            tk.Label(
                row, text=item["price"],
                font=("Arial", 10, "bold"), fg="#f0b8b1", bg=NAVY
            ).pack(side="right")

        self.order_total_label.config(text=f"Total: ${total:.2f}")
        self.order_btn.config(text=f"🛒  View Order ({len(self.order_items)})")

    def _clear_order(self):
        self.order_items = []
        self._refresh_order_panel()

    def _place_order(self):
        if not self.order_items:
            return
        # Simple confirmation popup
        win = tk.Toplevel(self.root)
        win.title("Order Placed")
        win.geometry("340x180")
        win.configure(bg=NAVY)
        win.resizable(False, False)
        tk.Label(
            win, text="✅  Order placed!",
            font=("Arial", 18, "bold"), fg=WHITE, bg=NAVY
        ).pack(pady=(36, 8))
        tk.Label(
            win, text="Pick up at the counter when your number is called.",
            font=("Arial", 11), fg="#b0c4f0", bg=NAVY, wraplength=280, justify="center"
        ).pack()
        tk.Button(
            win, text="Done", font=("Arial", 12, "bold"),
            fg=WHITE, bg=RED, activebackground="#a82c1e",
            relief="flat", padx=20, pady=8, cursor="hand2",
            command=lambda: [win.destroy(), self._clear_order(),
                             self._toggle_order_panel() if self.order_panel_visible else None]
        ).pack(pady=20)

    # ── Helpers ──────────────────────────────────────────────────
    def _clear_inner(self):
        for widget in self.inner_frame.winfo_children():
            widget.destroy()

    def _set_active_nav(self, active_key):
        for key, btn in self.nav_buttons.items():
            if key == active_key:
                btn.config(bg="#a82c1e", font=("Arial", 12, "bold"))
            else:
                btn.config(bg=RED, font=("Arial", 12))


if __name__ == "__main__":
    root = tk.Tk()
    root.title("MRG Canteen")
    app = CanteenApp(root)
    root.mainloop()