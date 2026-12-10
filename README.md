# [Wizualizacja list wiązanych, kolejki FIFO i stosu LIFO]

> Projekt miał na celu naukę o listach oraz pokazanie zasady działania kolejki oraz stosu

---

## Metryczka projektu

- **Autor:** [FRYDERYK RUTKOWSKI]
- **Nr indeksu / Grupa:** [185060 / Data Science]
- **Przedmiot:** [Algorytmy i struktury danych]
- **Data:** [10.12.2026]

---

## Opis projektu

Projekt obejmuje samodzielną implementację wybranych dynamicznych struktur danych w języku Python oraz aplikację okienkową (GUI) w bibliotece `tkinter`, umożliwiającą ich interaktywne testowanie i wizualizację powiązań między węzłami (`next_node`, `previous_node`, `head`, `tail`).

---

## Zaimplementowane struktury danych

Wszystkie struktury bazują na wspólnej klasie węzła `Node` (`Classes/Node.py`) przechowującej wartość (`value`) oraz referencje `next_node` i `previous_node`.

| Struktura | Klasa | Plik | Dziedziczenie / Kompozycja | Główne metody |
| --- | --- | --- | --- | --- |
| Lista jednokierunkowa | `SinglyLinkedList` | `Classes/Lists/SinglyLinkedList.py` | Klasa bazowa | `add_at_beginning`, `add_at_end`, `remove_from_beginning`, `remove_from_end`, `remove_value`, `find`, `count_elements`, `to_list` |
| Lista dwukierunkowa | `DoublyLinkedList` | `Classes/Lists/DoublyLinkedList.py` | Dziedziczy po `SinglyLinkedList` | j.w. + `to_list_reverse` |
| Lista cykliczna jednokierunkowa | `CircularSinglyLinkedList` | `Classes/CircularLists/CircularSinglyLinkedList.py` | Dziedziczy po `SinglyLinkedList` | j.w. (`tail.next_node -> head`) |
| Lista cykliczna dwukierunkowa | `CircularDoublyLinkedList` | `Classes/CircularLists/CircularDoublyLinkedList.py` | Dziedziczy po `DoublyLinkedList` | j.w. + `to_list_reverse` (`head.previous_node -> tail`) |
| Kolejka FIFO | `QueueFIFO` | `Classes/QueueFIFO.py` | Kompozycja (`SinglyLinkedList`) | `enqueue`, `dequeue`, `peek`, `count_elements`, `to_list` |
| Stos LIFO | `StackLIFO` | `Classes/StackLIFO.py` | Kompozycja (`SinglyLinkedList`) | `push`, `pop`, `peek`, `count_elements`, `to_list` |

---

## Struktura katalogów

```text
okienko/
├── main.py                                         # Punkt wejścia uruchamiający aplikację GUI
├── app.py                                          # Interfejs graficzny (Tkinter) i wizualizacja struktur
├── list.py                                         # Skrypt konsolowy z przykładowym testem struktur
└── Classes/
    ├── Node.py                                     # Klasa pojedynczego węzła
    ├── QueueFIFO.py                                # Kolejka FIFO
    ├── StackLIFO.py                                # Stos LIFO
    ├── Lists/
    │   ├── SinglyLinkedList.py                     # Lista jednokierunkowa
    │   └── DoublyLinkedList.py                     # Lista dwukierunkowa
    └── CircularLists/
        ├── CircularSinglyLinkedList.py             # Lista cykliczna jednokierunkowa
        └── CircularDoublyLinkedList.py             # Lista cykliczna dwukierunkowa
```

---

## Wymagania i uruchomienie

### Wymagania
- **Python 3.10+** (wykorzystana składnia adnotacji typów `Node | None`).
- Biblioteka standardowa `tkinter` (domyślnie dołączona do Pythona na Windows/macOS; na Linuxie może wymagać pakietu `python3-tk`).
- Brak zewnętrznych zależności (`pip install` nie jest wymagany).

### Uruchomienie aplikacji okienkowej (GUI)

```bash
python main.py
```

### Uruchomienie skryptu testowego w konsoli

```bash
python list.py
```

---

## Obsługa aplikacji okienkowej

1. Wybierz strukturę danych z listy rozwijanej **Struktura** (stan każdej struktury jest pamiętany niezależnie po przełączeniu).
2. Dla operacji wymagających argumentu wpisz liczbę całkowitą w polu **Wartość**.
3. Kliknij wybrany przycisk w sekcji **Operacje**, aby wywołać odpowiednią metodę klasy.
4. Obserwuj aktualizację panelu **Informacje** oraz schematu węzłów i strzałek na płótnie (wyszukany element z `find()` podświetla się na żółto).

### Zrzuty ekranu

<!-- [DO UZUPEŁNIENIA: Dodaj zrzuty ekranu działania aplikacji, np. do katalogu docs/ lub screenshots/] -->
<!-- ![Widok główny aplikacji](screenshots/main.png) -->

---

## Testy / Scenariusze testowe

Przypadki brzegowe:
- operacje na pustej strukturze (`remove_*`, `dequeue`, `pop`, `peek`, `find`)
- dodawanie i usuwanie jedynego elementu (`head == tail`)
- poprawność powiązań cyklicznych w `CircularSinglyLinkedList` i `CircularDoublyLinkedList`
- walidacja niepoprawnego wpisu w GUI

---

## Informacja o wykorzystaniu narzędzi AI

Zgodnie z wymogiem projektu:
- **Samodzielna implementacja:** wszystkie klasy struktur danych w katalogu `Classes/` (`Node`, `SinglyLinkedList`, `DoublyLinkedList`, `CircularSinglyLinkedList`, `CircularDoublyLinkedList`, `QueueFIFO`, `StackLIFO`) oraz skrypt testowy `list.py`.
- **Wsparcie narzędzia AI:** warstwa interfejsu graficznego (`app.py`) — układ okna, obsługa zdarzeń i rysowanie grafu węzłów w `tkinter`. GUI nie implementuje własnej logiki algorytmicznej i jedynie wywołuje metody napisanych klas.

[Nazwa wykorzystanego narzędzia AI: Środowisko Antigravity model językowy Claude Opus 5.5]
