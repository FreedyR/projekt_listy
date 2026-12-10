# ---------------------------------------------------------------------------
# Aplikacja okienkowa (GUI) w Tkinterze.
#
# UWAGA (wymóg projektu): ten plik - wygląd i obsługa okna - został
# przygotowany z pomocą narzędzia sztucznej inteligencji (asystent AI).
# Klasy struktur danych (Node, listy, QueueFIFO, StackLIFO) znajdują się
# w katalogu Classes i zostały napisane samodzielnie. GUI nie zawiera własnej
# implementacji algorytmów - każdy przycisk wywołuje metodę klasy struktury.
# ---------------------------------------------------------------------------
import tkinter as tk
from tkinter import ttk, messagebox

from Classes.Lists.SinglyLinkedList import SinglyLinkedList
from Classes.Lists.DoublyLinkedList import DoublyLinkedList
from Classes.CircularLists.CircularSinglyLinkedList import CircularSinglyLinkedList
from Classes.CircularLists.CircularDoublyLinkedList import CircularDoublyLinkedList
from Classes.QueueFIFO import QueueFIFO
from Classes.StackLIFO import StackLIFO

# Wymiary rysunku
NODE_W = 64          # szerokość prostokąta węzła
NODE_H = 40          # wysokość prostokąta węzła
GAP = 60             # odstęp między węzłami (miejsce na strzałki)
MARGIN_X = 100       # lewy margines (miejsce na "None" przed head)
NODE_Y = 120         # górna krawędź węzłów

# Kolory
NODE_FILL = "#dbeafe"
NODE_OUTLINE = "#1e3a8a"
FOUND_FILL = "#fde68a"
NEXT_COLOR = "#1e3a8a"
PREV_COLOR = "#b91c1c"
LABEL_COLOR = "#047857"

# Operacje dostępne dla danej struktury:
# (napis na przycisku, nazwa metody klasy, czy potrzebna wartość z pola)
LIST_OPERATIONS = [
    ("Dodaj na początku", "add_at_beginning", True),
    ("Dodaj na końcu", "add_at_end", True),
    ("Usuń z początku", "remove_from_beginning", False),
    ("Usuń z końca", "remove_from_end", False),
    ("Usuń wartość", "remove_value", True),
    ("Szukaj", "find", True),
]
QUEUE_OPERATIONS = [
    ("Enqueue (dodaj na koniec)", "enqueue", True),
    ("Dequeue (pobierz z początku)", "dequeue", False),
    ("Peek (podejrzyj pierwszy)", "peek", False),
]
STACK_OPERATIONS = [
    ("Push (połóż na wierzch)", "push", True),
    ("Pop (zdejmij z wierzchu)", "pop", False),
]


class LinkedListApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Listy wiązane, kolejka FIFO i stos LIFO")
        self.root.geometry("1100x620")
        self.root.minsize(850, 520)

        # Każda struktura ma własny obiekt - po przełączeniu stan jest zachowany.
        self.structures = {
            "Lista jednokierunkowa": SinglyLinkedList(),
            "Lista dwukierunkowa": DoublyLinkedList(),
            "Lista cykliczna jednokierunkowa": CircularSinglyLinkedList(),
            "Lista cykliczna dwukierunkowa": CircularDoublyLinkedList(),
            "Kolejka FIFO": QueueFIFO(),
            "Stos LIFO": StackLIFO(),
        }
        self.highlighted = None  # węzeł zwrócony przez find()

        self._build_widgets()
        self._on_structure_change()

    # ------------------------------------------------------------------ UI
    def _build_widgets(self):
        style = ttk.Style()
        style.configure("TButton", padding=(8, 4))

        # --- wybór struktury i pole wartości
        top = ttk.Frame(self.root, padding=10)
        top.pack(fill=tk.X)

        ttk.Label(top, text="Struktura:").pack(side=tk.LEFT)
        self.structure_var = tk.StringVar(value=next(iter(self.structures)))
        combo = ttk.Combobox(
            top,
            textvariable=self.structure_var,
            values=list(self.structures.keys()),
            state="readonly",
            width=32,
        )
        combo.pack(side=tk.LEFT, padx=(5, 20))
        combo.bind("<<ComboboxSelected>>", lambda e: self._on_structure_change())

        ttk.Label(top, text="Wartość (liczba całkowita):").pack(side=tk.LEFT)
        self.value_var = tk.StringVar()
        self.entry = ttk.Entry(top, textvariable=self.value_var, width=12)
        self.entry.pack(side=tk.LEFT, padx=5)

        # --- przyciski operacji (zależne od struktury)
        self.ops_frame = ttk.LabelFrame(self.root, text="Operacje", padding=8)
        self.ops_frame.pack(fill=tk.X, padx=10)

        # --- informacje o strukturze
        info = ttk.LabelFrame(self.root, text="Informacje", padding=8)
        info.pack(fill=tk.X, padx=10, pady=(8, 0))

        self.info_vars = {}
        rows = [
            ("content", "Zawartość (to_list):"),
            ("reverse", "Wstecz (to_list_reverse):"),
            ("head", "Początek (head):"),
            ("tail", "Koniec (tail):"),
            ("count", "Liczba elementów:"),
            ("result", "Wynik ostatniej operacji:"),
        ]
        for r, (key, text) in enumerate(rows):
            ttk.Label(info, text=text).grid(row=r, column=0, sticky="w")
            var = tk.StringVar(value="-")
            lbl = ttk.Label(info, textvariable=var, font=("Consolas", 10))
            lbl.grid(row=r, column=1, sticky="w", padx=8)
            self.info_vars[key] = var
            if key == "result":
                self.result_label = lbl

        # --- obszar rysowania z poziomym paskiem przewijania
        canvas_frame = ttk.Frame(self.root, padding=(10, 8, 10, 10))
        canvas_frame.pack(fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(canvas_frame, bg="white", highlightthickness=1,
                                highlightbackground="#cbd5e1")
        xscroll = ttk.Scrollbar(canvas_frame, orient=tk.HORIZONTAL,
                                command=self.canvas.xview)
        self.canvas.configure(xscrollcommand=xscroll.set)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        xscroll.pack(fill=tk.X)

    def _on_structure_change(self):
        self.highlighted = None
        for child in self.ops_frame.winfo_children():
            child.destroy()

        for text, method_name, needs_value in self._operations():
            ttk.Button(
                self.ops_frame,
                text=text,
                command=lambda m=method_name, n=needs_value: self._run_operation(m, n),
            ).pack(side=tk.LEFT, padx=3)

        self._set_result("Wybrano: " + self.structure_var.get(), "black")
        self._refresh()

    # ---------------------------------------------------------- pomocnicze
    @property
    def current(self):
        return self.structures[self.structure_var.get()]

    def _operations(self):
        if isinstance(self.current, QueueFIFO):
            return QUEUE_OPERATIONS
        if isinstance(self.current, StackLIFO):
            return STACK_OPERATIONS
        return LIST_OPERATIONS

    def _inner_list(self):
        """Lista, na której opiera się struktura (kolejka i stos mają własną
        SinglyLinkedList w polu _list) - potrzebna tylko do rysowania."""
        s = self.current
        if isinstance(s, (QueueFIFO, StackLIFO)):
            return s._list
        return s

    def _read_value(self):
        """Odczytuje liczbę całkowitą z pola. Przy błędzie zwraca None
        i pokazuje komunikat - struktura nie zmienia stanu."""
        text = self.value_var.get().strip()
        try:
            return int(text)
        except ValueError:
            if text == "":
                msg = "Pole wartości jest puste. Wpisz liczbę całkowitą."
            else:
                msg = f'"{text}" nie jest liczbą całkowitą. Wpisz np. 4, -7, 120.'
            self._set_result(msg, PREV_COLOR)
            messagebox.showerror("Niepoprawny wpis", msg)
            self.entry.focus_set()
            self.entry.select_range(0, tk.END)
            return None

    def _set_result(self, text, color):
        self.info_vars["result"].set(text)
        self.result_label.configure(foreground=color)

    def _warn(self, text):
        self._set_result(text, "#c2410c")
        messagebox.showwarning("Informacja", text)

    # ------------------------------------------------------------ operacje
    def _run_operation(self, method_name, needs_value):
        structure = self.current
        self.highlighted = None
        was_empty = structure.count_elements() == 0

        args = ()
        if needs_value:
            value = self._read_value()
            if value is None:
                self._refresh()
                return
            args = (value,)

        # Wywołanie metody klasy struktury danych
        result = getattr(structure, method_name)(*args)

        self._report(method_name, args, result, was_empty)
        self._refresh()

    def _report(self, method_name, args, result, was_empty):
        ok = "#15803d"
        value = args[0] if args else None

        if method_name in ("add_at_beginning", "add_at_end", "enqueue", "push"):
            where = {
                "add_at_beginning": "na początku",
                "add_at_end": "na końcu",
                "enqueue": "na końcu kolejki",
                "push": "na wierzchu stosu",
            }[method_name]
            self._set_result(f"{method_name}({value}) - dodano {value} {where}.", ok)
            self.value_var.set("")

        elif method_name in ("remove_from_beginning", "remove_from_end", "dequeue", "pop"):
            if result is None:
                self._warn(f"{method_name}() zwróciło None - struktura jest pusta.")
            else:
                self._set_result(f"{method_name}() - usunięto i zwrócono {result}.", ok)

        elif method_name == "remove_value":
            if result is None:
                if was_empty:
                    self._warn(f"remove_value({value}) zwróciło None - struktura jest pusta.")
                else:
                    self._warn(f"remove_value({value}) zwróciło None - brak wartości {value}.")
            else:
                self._set_result(f"remove_value({value}) - usunięto pierwsze wystąpienie {result}.", ok)

        elif method_name == "find":
            if result is None:
                if was_empty:
                    self._warn(f"find({value}) zwróciło None - struktura jest pusta.")
                else:
                    self._warn(f"find({value}) zwróciło None - nie znaleziono wartości {value}.")
            else:
                self.highlighted = result
                self._set_result(
                    f"find({value}) - znaleziono węzeł o wartości {result.value} (zaznaczony na żółto).", ok)

        elif method_name == "peek":
            if result is None:
                self._warn("peek() zwróciło None - kolejka jest pusta.")
            else:
                self._set_result(f"peek() - pierwszy element to {result} (nie został usunięty).", ok)

    # ---------------------------------------------------------- odświeżanie
    def _refresh(self):
        s = self.current
        lst = self._inner_list()

        self.info_vars["content"].set(str(s.to_list()))
        if hasattr(s, "to_list_reverse"):
            self.info_vars["reverse"].set(str(s.to_list_reverse()))
        else:
            self.info_vars["reverse"].set("- (tylko listy dwukierunkowe)")
        self.info_vars["head"].set(str(lst.head.value) if lst.head is not None else "None")
        self.info_vars["tail"].set(str(lst.tail.value) if lst.tail is not None else "None")
        self.info_vars["count"].set(str(s.count_elements()))

        self._draw()

    def _collect_nodes(self, lst):
        """Zbiera węzły od head po next_node - dokładnie count_elements()
        kroków, więc w listach cyklicznych nie ma nieskończonej pętli."""
        nodes = []
        current = lst.head
        for _ in range(lst.count_elements()):
            if current is None:
                break
            nodes.append(current)
            current = current.next_node
        return nodes

    def _head_tail_names(self):
        s = self.current
        if isinstance(s, QueueFIFO):
            return "head (przód)", "tail (tył)"
        if isinstance(s, StackLIFO):
            return "head (wierzchołek)", "tail (dno)"
        return "head", "tail"

    # ------------------------------------------------------------ rysowanie
    def _draw(self):
        c = self.canvas
        c.delete("all")
        lst = self._inner_list()
        nodes = self._collect_nodes(lst)

        if not nodes:
            c.create_text(30, 40, anchor="w", font=("Segoe UI", 12),
                          text="Struktura jest pusta  (head = None, tail = None)",
                          fill="#64748b")
            c.configure(scrollregion=(0, 0, 600, 200))
            return

        y = NODE_Y
        xs = [MARGIN_X + i * (NODE_W + GAP) for i in range(len(nodes))]
        head, tail = nodes[0], nodes[-1]

        # prostokąty węzłów
        for x, node in zip(xs, nodes):
            fill = FOUND_FILL if node is self.highlighted else NODE_FILL
            c.create_rectangle(x, y, x + NODE_W, y + NODE_H,
                               fill=fill, outline=NODE_OUTLINE, width=2)
            c.create_text(x + NODE_W / 2, y + NODE_H / 2, text=str(node.value),
                          font=("Segoe UI", 12, "bold"))

        # podpisy head / tail
        head_name, tail_name = self._head_tail_names()
        label_y = y - 55
        if head is tail:
            c.create_text(xs[0] + NODE_W / 2, label_y, fill=LABEL_COLOR,
                          font=("Segoe UI", 10, "bold"), text=f"{head_name} / {tail_name}")
        else:
            c.create_text(xs[0] + NODE_W / 2, label_y, fill=LABEL_COLOR,
                          font=("Segoe UI", 10, "bold"), text=head_name)
            c.create_text(xs[-1] + NODE_W / 2, label_y, fill=LABEL_COLOR,
                          font=("Segoe UI", 10, "bold"), text=tail_name)

        # strzałki między sąsiadami - rysowane na podstawie rzeczywistych
        # pól next_node / previous_node węzłów
        for i in range(len(nodes) - 1):
            a, b = nodes[i], nodes[i + 1]
            x1, x2 = xs[i] + NODE_W, xs[i + 1]
            has_next = a.next_node is b
            has_prev = b.previous_node is a
            if has_next and has_prev:
                c.create_line(x1, y + 13, x2, y + 13, arrow=tk.LAST,
                              width=2, fill=NEXT_COLOR)
                c.create_line(x2, y + NODE_H - 13, x1, y + NODE_H - 13,
                              arrow=tk.LAST, width=2, fill=PREV_COLOR)
            elif has_next:
                c.create_line(x1, y + NODE_H / 2, x2, y + NODE_H / 2,
                              arrow=tk.LAST, width=2, fill=NEXT_COLOR)
            elif has_prev:
                c.create_line(x2, y + NODE_H / 2, x1, y + NODE_H / 2,
                              arrow=tk.LAST, width=2, fill=PREV_COLOR)

        # koniec listy: tail.next_node -> head (cykl) albo None
        if tail.next_node is head:
            bottom = y + NODE_H + 35
            sx = xs[-1] + NODE_W * 0.65
            ex = xs[0] + NODE_W * 0.35
            c.create_line(sx, y + NODE_H, sx, bottom, ex, bottom, ex, y + NODE_H,
                          arrow=tk.LAST, width=2, fill=NEXT_COLOR)
            c.create_text((sx + ex) / 2, bottom + 12, fill=NEXT_COLOR,
                          font=("Segoe UI", 9), text="tail.next_node → head (powrót do początku)")
        elif tail.next_node is None:
            x = xs[-1] + NODE_W
            c.create_line(x, y + NODE_H / 2, x + 35, y + NODE_H / 2,
                          arrow=tk.LAST, width=2, fill=NEXT_COLOR)
            c.create_text(x + 40, y + NODE_H / 2, anchor="w", text="None",
                          font=("Segoe UI", 10, "italic"), fill="#64748b")

        # początek listy dwukierunkowej: head.previous_node -> tail (cykl) albo None
        if isinstance(lst, DoublyLinkedList):
            if head.previous_node is tail:
                top = y - 28
                sx = xs[0] + NODE_W * 0.35
                ex = xs[-1] + NODE_W * 0.65
                c.create_line(sx, y, sx, top, ex, top, ex, y,
                              arrow=tk.LAST, width=2, fill=PREV_COLOR)
                c.create_text((sx + ex) / 2, top - 10, fill=PREV_COLOR,
                              font=("Segoe UI", 9), text="head.previous_node → tail")
            elif head.previous_node is None:
                x = xs[0]
                c.create_line(x, y + NODE_H / 2, x - 35, y + NODE_H / 2,
                              arrow=tk.LAST, width=2, fill=PREV_COLOR)
                c.create_text(x - 40, y + NODE_H / 2, anchor="e", text="None",
                              font=("Segoe UI", 10, "italic"), fill="#64748b")

        # legenda
        legend_y = y + NODE_H + 80
        c.create_line(30, legend_y, 70, legend_y, arrow=tk.LAST, width=2, fill=NEXT_COLOR)
        c.create_text(78, legend_y, anchor="w", text="next_node", fill=NEXT_COLOR)
        if isinstance(lst, DoublyLinkedList):
            c.create_line(200, legend_y, 160, legend_y, arrow=tk.LAST, width=2, fill=PREV_COLOR)
            c.create_text(208, legend_y, anchor="w", text="previous_node", fill=PREV_COLOR)

        c.configure(scrollregion=(0, 0, xs[-1] + NODE_W + 120, legend_y + 30))


def run():
    root = tk.Tk()
    LinkedListApp(root)
    root.mainloop()


if __name__ == "__main__":
    run()
