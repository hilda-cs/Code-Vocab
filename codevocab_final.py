"""CodeVocab: a small English vocabulary practice app for beginners."""
import os
import random
import sqlite3
import tkinter as tk
from datetime import date, datetime, timedelta
from tkinter import ttk, messagebox

# Dark slate palette with indigo accents; all UI styling uses tkinter/ttk.
COLORS = {
    "bg": "#0f172a", "card": "#1e293b", "accent": "#6366f1",
    "text": "#f8fafc", "muted": "#94a3b8", "emerald": "#10b981",
    "rose": "#f43f5e", "input": "#111c32", "line": "#334155",
}

# Keep the original three-field vocabulary records intact.
words = [
('Abstraction', 'Hiding implementation details behind a simpler interface', 'انتزاع'),
('Concurrency', 'Executing multiple tasks with overlapping progress', 'هم‌روندی'),
('Recursion', 'A technique where a function calls itself', 'بازگشت'),
('Data Structure', 'A way to organize data for efficient access', 'ساختار داده'),
('Hash Table', 'A key-value structure using a hash function', 'جدول درهم‌سازی'),
('Binary Search', 'Searching sorted data by repeatedly halving the range', 'جست‌وجوی دودویی'),
('Time Complexity', 'How an algorithm\'s running time scales with input size', 'پیچیدگی زمانی'),
('Big O Notation', 'A notation describing an algorithm\'s asymptotic growth', 'نماد اُ بزرگ'),
('Pointer', 'A value that refers to a memory address', 'اشاره‌گر'),
('Memory Allocation', 'Reserving memory for data during program execution', 'تخصیص حافظه'),
('Garbage Collection', 'Automatic reclamation of memory no longer in use', 'جمع‌آوری زباله'),
('Exception Handling', 'Managing runtime errors without abruptly stopping a program', 'مدیریت استثنا'),
('Inheritance', 'A mechanism for deriving a class from another class', 'وراثت'),
('Polymorphism', 'The ability to use one interface with different implementations', 'چندریختی'),
('Encapsulation', 'Bundling data with methods and controlling access to it', 'کپسوله‌سازی'),
('Normalization', 'Structuring database tables to reduce duplicated data', 'نرمال‌سازی'),
('Transaction', 'A group of database operations treated as one unit', 'تراکنش'),
('Version Control', 'Tracking and managing changes to source code', 'کنترل نسخه'),
('Load Balancing', 'Distributing work across multiple servers or resources', 'توزیع بار'),
('Queue', 'A data structure that follows first-in first-out order', 'صف'),
('Stack', 'A data structure that follows last-in first-out order', 'پشته'),
('Linked List', 'A linear data structure where elements are in nodes', 'لیست پیوندی'),
('Tree', 'A hierarchical data structure with a root and branches', 'درخت'),
('Graph', 'A set of nodes connected by edges', 'گراف'),
('Array', 'A collection of elements stored at contiguous memory locations', 'آرایه'),
('Dictionary', 'A collection of key-value pairs with unique keys', 'واژه‌نامه'),
('Set', 'A collection of unique elements without duplicates', 'مجموعه'),
('Thread', 'An independent sequence of execution within a process', 'رشته'),
('Process', 'An instance of a executing program', 'فرآیند'),
('Mutex', 'A locking mechanism that allows only one thread to access a resource', 'قفل انحصاری'),
('Semaphore', 'A signaling mechanism to control access to a resource', 'پرچم'),
('Deadlock', 'A state where two or more processes wait for each other', 'بن‌بست'),
('Race Condition', 'A bug where outcome depends on timing of uncontrollable events', 'شرایط مسابقه'),
('Cache', 'A hardware or software component that stores data for fast retrieval', 'کش'),
('Buffer', 'A region of memory used to store data temporarily', 'بافر'),
('Parser', 'A program that analyzes and interprets input strings', 'تجزیه‌گر'),
('Compiler', 'A program that translates source code to machine code', 'کامپایلر'),
('Interpreter', 'A program that executes code directly without compilation', 'مفسر'),
('Debugger', 'A tool used to test and find bugs in code', 'اشکال‌زدای'),
('Refactoring', 'Restructuring code without changing its external behavior', 'بازسازی'),
('Design Pattern', 'A reusable solution to a common problem in software design', 'الگوی طراحی'),
('API Endpoint', 'A specific URL where an API can be accessed', 'نقطه پایانی API'),
('REST', 'An architectural style for network application design', 'REST'),
('GraphQL', 'A query language for APIs and server runtime', 'گراف‌کیوال'),
('WebSocket', 'A communication protocol over a single TCP connection', 'وب‌ساکت'),
('Middleware', 'Software that provides services to other software', 'میان‌افزار'),
('Framework', 'A platform for developing software applications', 'فریمورک'),
('Library', 'A collection of pre-written code for common tasks', 'کتابخانه'),
('Module', 'A file containing code and definitions', 'ماژول'),
('Package', 'A namespace which contains multiple modules', 'بسته'),
('Namespace', 'A container for a group of identifiers', 'فضای نام'),
('Constructor', 'A special method for creating and initializing an object', 'سازنده'),
('Destructor', 'A method called when an object is destroyed', 'ویرانگر'),
('Interface', 'A contract that defines what a class must do', 'رابط'),
('Abstract Class', 'A class that cannot be instantiated', 'کلاس انتزاعی'),
('Method Overloading', 'Defining multiple methods with the same name but different parameters', 'بارگذاری متد'),
('Method Overriding', 'Redefining a method in a subclass', 'بازتعریف متد'),
('Composition', 'Building complex objects by combining simpler ones', 'ترکیب'),
('Aggregation', 'A special form of association representing ownership', 'تجمیع'),
('Dependency Injection', 'A technique where dependencies are provided to a class', 'تزریق وابستگی'),
]

acronyms = [
('API', 'Application Programming Interface: rules that let software communicate.', 'This API lets the app request weather data.', 'ay-pee-eye (A.P.I.)', 'رابط برنامه‌نویسی کاربردی'),
('HTML', 'HyperText Markup Language: markup used to structure web pages.', 'HTML gives a page its headings and paragraphs.', 'aych-tee-em-el (H.T.M.L.)', 'زبان نشانه‌گذاری فرامتن'),
('CSS', 'Cascading Style Sheets: rules that control a web page\'s appearance.', 'CSS changes the color of the heading.', 'see-ess-ess (C.S.S.)', 'شیوه‌نامه آبشاری'),
('SQL', 'Structured Query Language: language for working with relational databases.', 'Use SQL to find a student\'s score.', 'ess-cue-el; often sequel', 'زبان پرس‌وجوی ساخت‌یافته'),
('JSON', 'JavaScript Object Notation: a text format for exchanging data.', 'The server sends the settings as JSON.', 'JAY-sən (often jay-sawn)', 'قالب تبادل دادهٔ جاوااسکریپت'),
('DOM', 'Document Object Model: a tree representation of a web page.', 'JavaScript updates the DOM after a click.', 'dee-oh-em (D.O.M.)', 'مدل شیءگرای سند'),
('GUI', 'Graphical User Interface: controls people use through a visual display.', 'The GUI has a button to start the quiz.', 'goo-ee or gee-you-eye', 'رابط کاربری گرافیکی'),
('CLI', 'Command-Line Interface: a way to use a program by typing commands.', 'Run the tool from the CLI.', 'see-el-eye (C.L.I.)', 'رابط خط فرمان'),
('IDE', 'Integrated Development Environment: an editor with tools for building software.', 'The IDE can help find a syntax error.', 'eye-dee-ee (I.D.E.)', 'محیط توسعهٔ یکپارچه'),
('URL', 'Uniform Resource Locator: the address of a resource on the web.', 'Paste the URL into the browser.', 'you-are-el; often er-ul', 'نشانی یکتای منبع'),
('HTTP', 'Hypertext Transfer Protocol: rules for transferring web content.', 'HTTP carries a request to a web server.', 'aych-tee-tee-pee', 'پروتکل انتقال ابرمتن'),
('HTTPS', 'Hypertext Transfer Protocol Secure: HTTP protected with encryption.', 'HTTPS helps protect data sent to a website.', 'aych-tee-tee-pee-ess', 'پروتکل امن انتقال ابرمتن'),
('CPU', 'Central Processing Unit: the processor that executes program instructions.', 'The CPU runs the program\'s instructions.', 'see-pee-you (C.P.U.)', 'واحد پردازش مرکزی'),
('RAM', 'Random Access Memory: temporary working memory used by active programs.', 'More RAM can help run several apps at once.', 'ram (as a word) or R.A.M.', 'حافظهٔ دسترسی تصادفی'),
('GPU', 'Graphics Processing Unit: a processor designed for graphics and parallel work.', 'The GPU helps render the game\'s graphics.', 'gee-pee-you (G.P.U.)', 'واحد پردازش گرافیکی'),
('OS', 'Operating System: software that manages a computer and its applications.', 'The OS manages files and devices.', 'oh-ess (O.S.)', 'سیستم‌عامل'),
('SDK', 'Software Development Kit: tools and libraries for building software.', 'Install the SDK to build the mobile app.', 'ess-dee-kay (S.D.K.)', 'کیت توسعهٔ نرم‌افزار'),
('SSH', 'Secure Shell: an encrypted protocol for remote login and commands.', 'Use SSH to connect securely to the server.', 'ess-ess-aych', 'پوستهٔ امن'),
('OOP', 'Object-Oriented Programming: a style that organizes code around objects.', 'OOP groups data and behavior into objects.', 'oh-oh-pee (O.O.P.)', 'برنامه‌نویسی شیءگرا'),
('IP', 'Internet Protocol: rules for addressing and routing data across networks.', 'An IP address identifies a network interface.', 'eye-pee (I.P.)', 'پروتکل اینترنت'),
('LAN', 'Local Area Network: a network that covers a small area.', 'The office LAN connects all computers.', 'lan (as a word)', 'شبکه محلی'),
('WAN', 'Wide Area Network: a network that covers a large geographic area.', 'The internet is the largest WAN.', 'wan (as a word)', 'شبکه گسترده'),
('VPN', 'Virtual Private Network: a secure connection over a public network.', 'Use VPN to access the company network securely.', 'vee-pee-en (V.P.N.)', 'شبکه خصوصی مجازی'),
('DNS', 'Domain Name System: translates domain names to IP addresses.', 'DNS finds the server\'s IP from the URL.', 'dee-en-ess (D.N.S.)', 'سامانه نام دامنه'),
('CDN', 'Content Delivery Network: a geographically distributed network of servers.', 'CDN speeds up content delivery.', 'see-dee-en (C.D.N.)', 'شبکه تحویل محتوا'),
('CMS', 'Content Management System: software to create and manage digital content.', 'WordPress is a popular CMS.', 'see-em-ess (C.M.S.)', 'سامانه مدیریت محتوا'),
('CRUD', 'Create, Read, Update, Delete: the four basic operations in persistent storage.', 'The app implements CRUD operations.', 'crud (as a word)', 'ایجاد، خواندن، به‌روزرسانی، حذف'),
('ORM', 'Object-Relational Mapping: a technique to convert data between systems.', 'Use ORM to map database tables to classes.', 'or-em (O.R.M.)', 'نگاشت شیء‌رابطه'),
('MVC', 'Model-View-Controller: a pattern for organizing code.', 'The MVC pattern separates concerns.', 'em-vee-see (M.V.C.)', 'مدل‌نما‌کنترلر'),
('SaaS', 'Software as a Service: software delivered over the internet.', 'The company uses SaaS for email.', 'sass (as a word)', 'نرم‌افزار به‌عنوان سرویس'),
('PaaS', 'Platform as a Service: a platform for customers to develop software.', 'Deploy your app on a PaaS.', 'pahs (as a word)', 'پلتفرم به‌عنوان سرویس'),
('IaaS', 'Infrastructure as a Service: virtualized computing resources over the internet.', 'IaaS provides virtual servers.', 'eass (as a word)', 'زیرساخت به‌عنوان سرویس'),
('IoT', 'Internet of Things: the network of physical devices.', 'IoT connects smart home devices.', 'eye-oh-tee (I.O.T.)', 'اینترنت اشیا'),
('AI', 'Artificial Intelligence: simulation of human intelligence by machines.', 'AI can recognize images.', 'ay-eye (A.I.)', 'هوش مصنوعی'),
('ML', 'Machine Learning: a branch of AI that learns from data.', 'ML models improve with experience.', 'em-el (M.L.)', 'یادگیری ماشین'),
('NLP', 'Natural Language Processing: interaction between computers and human language.', 'NLP processes text data.', 'en-el-pee (N.L.P.)', 'پردازش زبان طبیعی'),
('UI', 'User Interface: the space where interactions between machines and humans occur.', 'The UI design is user-friendly.', 'you-eye (U.I.)', 'رابط کاربری'),
('UX', 'User Experience: how a user interacts with a product.', 'Good UX improves user satisfaction.', 'ucks (as a word)', 'تجربه کاربری'),
('Regex', 'Regular Expression: a sequence of characters defining a search pattern.', 'Use regex to validate email format.', 'reg-ex (as a word)', 'عبارت باقاعده'),
    ('YAML', 'YAML Ain\'t Markup Language: a human-readable data serialization format.', 'Config files often use YAML syntax.', 'yam-əl (Y.A.M.L.)', 'ای‌وای‌ال - زبان نشانه‌نگاری انسانی'),
]

# Each item is a dict with type, term, definition, use, pronunciation and Persian.
def make_bank():
    bank = []
    pronunciations = {
        "Abstraction": "ab-strak-shən",
        "Concurrency": "kən-kur-en-see",
        "Recursion": "ree-kur-zhən",
        "Data Structure": "day-tə struk-chər",
        "Hash Table": "hash tay-bl",
        "Binary Search": "bye-nuh-ree surch",
        "Time Complexity": "tym kum-plex-ih-tee",
        "Big O Notation": "big oh noh-tay-shən",
        "Pointer": "poy-ntər",
        "Memory Allocation": "mem-uh-ree al-oh-kay-shən",
        "Garbage Collection": "gar-bij kə-lek-shən",
        "Exception Handling": "ik-sep-shən han-dling",
        "Inheritance": "in-her-ih-tuhns",
        "Polymorphism": "pol-ee-mor-fiz-əm",
        "Encapsulation": "en-cap-suh-lay-shən",
        "Normalization": "nor-muh-luh-zay-shən",
        "Transaction": "tran-zak-shən",
        "Version Control": "ver-zhən kən-trohl",
        "Load Balancing": "lohde bal-uhns-ing",
        "Queue": "kyoo",
        "Stack": "stak",
        "Linked List": "linkt list",
        "Tree": "tree",
        "Graph": "graf",
        "Array": "uh-ray",
        "Dictionary": "dik-shuh-ner-ee",
        "Set": "set",
        "Thread": "thred",
        "Process": "pros-es",
        "Mutex": "myu-teks",
        "Semaphore": "sem-uh-for",
        "Deadlock": "ded-lok",
        "Race Condition": "rays kən-dish-ən",
        "Cache": "kash",
        "Buffer": "buf-ər",
        "Parser": "par-sər",
        "Compiler": "kəm-py-lər",
        "Interpreter": "in-tur-pret-ər",
        "Debugger": "dee-bug-ər",
        "Refactoring": "ree-fak-tor-ing",
        "Design Pattern": "dih-zyn pat-ərn",
        "API Endpoint": "ay-pee-eye end-poynt",
        "REST": "rest",
        "GraphQL": "graph-kwal",
        "WebSocket": "web sok-it",
        "Middleware": "midl-wair",
        "Framework": "fram-wurk",
        "Library": "ly-brer-ee",
        "Module": "mod-yool",
        "Package": "pak-ij",
        "Namespace": "neym-speys",
        "Constructor": "kən-struk-tər",
        "Destructor": "dee-struk-tər",
        "Interface": "in-tər-fays",
        "Abstract Class": "ab-strakt klas",
        "Method Overloading": "meth-oh-vər-loh-ding",
        "Method Overriding": "meth-oh-vər-ry-ding",
        "Composition": "kom-pə-zish-ən",
        "Aggregation": "ag-ree-gay-shən",
        "Dependency Injection": "dee-pen-den-see in-jek-shən"
    }

    for term, definition, persian in words:
        bank.append(dict(kind="regular", term=term, definition=definition,
                         use="Example: Use “%s” when talking about %s." % (term, definition.lower()),
                         pronunciation=pronunciations[term], persian=persian))
    for term, definition, use, pronunciation, persian in acronyms:
        bank.append(dict(kind="acronym", term=term, definition=definition, use=use,
                         pronunciation=pronunciation, persian=persian))
    return bank

BANK = make_bank()
BANK_BY_TERM = {item["term"]: item for item in BANK}


def database_path():
    try:
        folder = os.path.dirname(os.path.abspath(__file__))
    except NameError:
        folder = os.getcwd()
    return os.path.join(folder, "vocabulary.db")


def connect_database(path=None):
    db = sqlite3.connect(path or database_path())
    db.execute("PRAGMA foreign_keys = ON")
    db.execute("""CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        full_name TEXT NOT NULL)""")
    db.execute("""CREATE TABLE IF NOT EXISTS mistakes (
        username TEXT, word TEXT, review_date TEXT,
        PRIMARY KEY (username,word))""")
    db.execute("""CREATE TABLE IF NOT EXISTS usage_dates (
        username TEXT NOT NULL, usage_date TEXT NOT NULL,
        PRIMARY KEY (username, usage_date))""")
    db.execute("""CREATE TABLE IF NOT EXISTS quiz_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT NOT NULL,
        quiz_date TEXT NOT NULL, score INTEGER NOT NULL, total INTEGER NOT NULL)""")
    db.execute("""CREATE TABLE IF NOT EXISTS learned_words (
        username TEXT NOT NULL, word TEXT NOT NULL, updated_date TEXT NOT NULL,
        PRIMARY KEY (username, word))""")
    # Migrate databases created by older versions without losing learner records.
    for table in ("mistakes", "usage_dates", "quiz_history", "learned_words"):
        columns = {row[1] for row in db.execute("PRAGMA table_info(%s)" % table)}
        if "student" in columns and "username" not in columns:
            db.execute("ALTER TABLE %s RENAME COLUMN student TO username" % table)
    # Existing installations used the entered name as the student key; retain it
    # as the initial username/full name until the learner updates their profile.
    for table in ("mistakes", "usage_dates", "quiz_history", "learned_words"):
        if "username" in {row[1] for row in db.execute("PRAGMA table_info(%s)" % table)}:
            db.execute("INSERT OR IGNORE INTO users(username, full_name) SELECT DISTINCT username, username FROM %s WHERE username IS NOT NULL AND username != ''" % table)
    db.commit()
    return db


def get_daily_items(db, username, on_date=None, rng=None):
    """Select ten unique items: 5 fresh regular, 3 fresh acronyms, then reviews."""
    today = on_date or date.today().isoformat()
    rng = rng or random
    due_rows = db.execute("SELECT word FROM mistakes WHERE username=? AND review_date<=?", (username, today)).fetchall()
    due = {row[0] for row in due_rows if row[0] in BANK_BY_TERM}
    pending_rows = db.execute("SELECT word FROM mistakes WHERE username=?", (username,)).fetchall()
    pending = {row[0] for row in pending_rows}
    selected = []
    selected_names = set()

    def choose(candidates, count, shuffle=True):
        candidates = [x for x in candidates if x["term"] not in selected_names]
        if shuffle:
            rng.shuffle(candidates)
        take = candidates[:count]
        selected.extend(take)
        selected_names.update(x["term"] for x in take)
        return len(take)

    regular = [x for x in BANK if x["kind"] == "regular"]
    acr = [x for x in BANK if x["kind"] == "acronym"]
    fresh_reg = [x for x in regular if x["term"] not in pending]
    fresh_acr = [x for x in acr if x["term"] not in pending]
    choose(fresh_reg, 5)
    choose(fresh_acr, 3)
    # Reserve type-specific review slots after fresh items have been chosen.
    for kind, target in (("regular", 1), ("acronym", 1)):
        dates = dict(db.execute("SELECT word, review_date FROM mistakes WHERE username=?", (username,)).fetchall())
        candidates = [x for x in BANK if x["kind"] == kind and x["term"] in due and x["term"] not in selected_names]
        candidates.sort(key=lambda x: dates.get(x["term"], ""))
        if candidates:
            oldest = dates.get(candidates[0]["term"], "")
            tied = [x for x in candidates if dates.get(x["term"], "") == oldest]
            rng.shuffle(tied)
            candidates = tied + [x for x in candidates if x not in tied]
        choose(candidates, target, shuffle=False)
        if len([x for x in selected if x["kind"] == kind and x["term"] in due]) < 1:
            fresh_unused = [x for x in (regular if kind == "regular" else acr) if x["term"] not in pending and x["term"] not in selected_names]
            choose(fresh_unused, 1)
    # Extreme shortage: additional due items first, then pending not-yet-due items.
    if len(selected) < 10:
        choose([x for x in BANK if x["term"] in due], 10 - len(selected))
    if len(selected) < 10:
        choose([x for x in BANK if x["term"] in pending and x["term"] not in due], 10 - len(selected))
    # Last resort only if bank size changes in the future; never duplicate.
    if len(selected) < min(10, len(BANK)):
        choose([x for x in BANK if x["term"] not in selected_names], 10 - len(selected))
    return selected[:10]


def make_choices(item, rng=None):
    rng = rng or random
    pool = [x["definition"] for x in BANK if x["term"] != item["term"] and x["definition"] != item["definition"]]
    choices = rng.sample(pool, 3) + [item["definition"]]
    rng.shuffle(choices)
    return choices


def record_answer(db, username, term, correct, answered_on=None):
    today = answered_on or date.today().isoformat()
    tomorrow = (date.fromisoformat(today) + timedelta(days=1)).isoformat()
    with db:
        if correct:
            db.execute("DELETE FROM mistakes WHERE username=? AND word=?", (username, term))
            db.execute("INSERT OR REPLACE INTO learned_words(username,word,updated_date) VALUES(?,?,?)", (username, term, today))
        else:
            db.execute("INSERT OR REPLACE INTO mistakes(username,word,review_date) VALUES(?,?,?)", (username, term, tomorrow))
            db.execute("DELETE FROM learned_words WHERE username=? AND word=?", (username, term))


def track_usage(db, username, on_date=None):
    day = on_date or date.today().isoformat()
    with db:
        db.execute("INSERT OR IGNORE INTO usage_dates(username,usage_date) VALUES(?,?)", (username, day))
    return db.execute("SELECT COUNT(*) FROM usage_dates WHERE username=?", (username,)).fetchone()[0]


def save_quiz(db, username, score, total, on_date=None):
    with db:
        db.execute("INSERT INTO quiz_history(username,quiz_date,score,total) VALUES(?,?,?,?)",
                   (username, on_date or date.today().isoformat(), score, total))


class CodeVocabApp:
    def __init__(self, root):
        self.root = root
        self.db = connect_database()
        self.username = ""
        self.full_name = ""
        self.daily_count = 0
        self.daily_items = []
        self.card_index = 0
        self.card_revealed = False
        self.quiz_index = 0
        self.quiz_score = 0
        self.quiz_records = []
        self.current_choices = []
        self.busy = False
        root.title("CodeVocab")
        root.geometry("760x620")
        root.minsize(500, 420)
        root.protocol("WM_DELETE_WINDOW", self.close)
        self.style = ttk.Style()
        try:
            self.style.theme_use("clam")
        except tk.TclError:
            pass
        root.configure(background=COLORS["bg"])
        self.style.configure("TFrame", background=COLORS["bg"])
        self.style.configure("Card.TFrame", background=COLORS["card"], relief="flat")
        self.style.configure("TLabel", background=COLORS["bg"], foreground=COLORS["text"], font=("TkDefaultFont", 10))
        self.style.configure("Title.TLabel", background=COLORS["bg"], foreground=COLORS["text"], font=("TkDefaultFont", 23, "bold"))
        self.style.configure("Muted.TLabel", background=COLORS["bg"], foreground=COLORS["muted"])
        self.style.configure("Card.TLabel", background=COLORS["card"], foreground=COLORS["text"])
        self.style.configure("TButton", background=COLORS["card"], foreground=COLORS["text"], padding=(14, 9), borderwidth=0, font=("TkDefaultFont", 10, "bold"))
        self.style.map("TButton", background=[("active", COLORS["accent"]), ("pressed", COLORS["accent"])], foreground=[("active", COLORS["text"])])
        self.style.configure("Accent.TButton", background=COLORS["accent"], foreground=COLORS["text"], padding=(16, 10))
        self.style.map("Accent.TButton", background=[("active", "#818cf8"), ("pressed", "#4f46e5")])
        self.style.configure("TEntry", fieldbackground=COLORS["input"], foreground=COLORS["text"], insertcolor=COLORS["text"], padding=8)
        self.style.configure("TScrollbar", background=COLORS["card"], troughcolor=COLORS["bg"], arrowcolor=COLORS["muted"])
        self.show_name_screen()

    def clear(self):
        for child in self.root.winfo_children():
            child.destroy()

    def page(self, title, subtitle=None):
        self.clear()
        outer = ttk.Frame(self.root, padding=26)
        outer.pack(fill="both", expand=True)
        ttk.Label(outer, text=title, style="Title.TLabel").pack(anchor="w", pady=(0, 5))
        if subtitle:
            ttk.Label(outer, text=subtitle, style="Muted.TLabel", wraplength=700).pack(anchor="w", pady=(0, 18))
        content = ttk.Frame(outer, style="Card.TFrame", padding=22)
        content.pack(fill="both", expand=True)
        return outer, content

    def show_name_screen(self):
        outer, content = self.page("CodeVocab", "Build your computer vocabulary one short practice session at a time.")
        ttk.Label(content, text="Enter your username:", style="Card.TLabel").pack(anchor="w", pady=(20, 5))
        self.username_var = tk.StringVar()
        username_entry = ttk.Entry(content, textvariable=self.username_var, width=38)
        username_entry.pack(anchor="w")
        ttk.Label(content, text="Enter your full name:", style="Card.TLabel").pack(anchor="w", pady=(12, 5))
        self.fullname_var = tk.StringVar()
        fullname_entry = ttk.Entry(content, textvariable=self.fullname_var, width=38)
        fullname_entry.pack(anchor="w")
        self.name_error = ttk.Label(content, foreground="#b42318")
        self.name_error.pack(anchor="w", pady=6)
        ttk.Button(content, text="Continue", style="Accent.TButton", command=self.start).pack(anchor="w", pady=4)
        username_entry.focus_set()

    def start(self):
        username = self.username_var.get().strip()
        full_name = self.fullname_var.get().strip()
        if not username:
            self.name_error.config(text="Please enter your username.")
            return
        if not full_name:
            self.name_error.config(text="Please enter your full name.")
            return
        # Save or update user in database
        with self.db:
            self.db.execute("INSERT OR REPLACE INTO users(username, full_name) VALUES(?, ?)", (username, full_name))
        self.username = username
        self.full_name = full_name
        self.daily_count = track_usage(self.db, username)
        self.show_menu()

    def header(self, frame):
        ttk.Label(frame, text="User: %s (%s)    |    Today: %s    |    Day %d" %
                  (self.username, self.full_name, date.today().isoformat(), self.daily_count)).pack(anchor="w", pady=(0, 12))

    def show_menu(self):
        self.root.unbind("<Return>")
        outer, content = self.page("Welcome to CodeVocab", "Choose an activity.")
        self.header(content)
        for text, command in [("1. Flashcards & Quiz", self.begin_cards),
                              ("2. Score History", self.show_history),
                              ("3. Practiced Words", self.show_learned),
                              ("4. Mistakes", self.show_mistakes)]:
            ttk.Button(content, text=text, command=command).pack(fill="x", pady=5, ipady=8)
        ttk.Label(content, text="Consistency is the key to mastery: Small daily steps build great programmers! 🚀", wraplength=650).pack(anchor="w", pady=18)

    def begin_cards(self):
        self.daily_items = get_daily_items(self.db, self.username)
        if len(self.daily_items) < 10:
            messagebox.showinfo("Practice", "There are not enough unique vocabulary items for a full quiz.")
            return
        self.card_index = 0
        self.card_revealed = False
        self.show_card()

    def show_card(self):
        item = self.daily_items[self.card_index]
        _, content = self.page("Flashcards", "Card %d of %d" % (self.card_index + 1, len(self.daily_items)))
        self.header(content)
        ttk.Label(content, text=item["term"], style="Card.TLabel", font=("TkDefaultFont", 30, "bold")).pack(pady=(30, 5))
        ttk.Label(content, text="Pronunciation: " + item["pronunciation"], wraplength=650).pack(pady=5)
        self.card_details = ttk.Frame(content)
        self.card_details.pack(fill="x", pady=18)
        if self.card_revealed:
            ttk.Label(self.card_details, text="English meaning: " + item["definition"], wraplength=680).pack(anchor="w", pady=3)
            ttk.Label(self.card_details, text="Usage in CS: " + item["use"], wraplength=680).pack(anchor="w", pady=3)
            ttk.Label(self.card_details, text="Persian: " + item["persian"], wraplength=680).pack(anchor="w", pady=3)
        buttons = ttk.Frame(content); buttons.pack(side="bottom", fill="x", pady=10)
        ttk.Button(buttons, text="Back to menu", command=self.show_menu).pack(side="left")
        label = "Next card" if self.card_revealed and self.card_index < 9 else ("Start quiz" if self.card_revealed else "Reveal meaning")
        ttk.Button(buttons, text=label, command=self.card_enter).pack(side="right")
        self.root.bind("<Return>", self.card_enter_event)

    def card_enter_event(self, event):
        self.card_enter()
        return "break"

    def card_enter(self):
        if self.busy:
            return
        self.busy = True
        try:
            if not self.card_revealed:
                self.card_revealed = True
                self.show_card()
            elif self.card_index < len(self.daily_items) - 1:
                self.card_index += 1
                self.card_revealed = False
                self.show_card()
            else:
                self.start_quiz()
        finally:
            self.busy = False

    def start_quiz(self):
        self.root.unbind("<Return>")
        self.quiz_index = 0; self.quiz_score = 0; self.quiz_records = []
        self.show_question()

    def show_question(self):
        item = self.daily_items[self.quiz_index]
        self.current_choices = make_choices(item)
        _, content = self.page("Quiz", "Question %d of 10" % (self.quiz_index + 1))
        self.header(content)
        ttk.Label(content, text="What does %s mean?" % item["term"], font=("TkDefaultFont", 17, "bold"), wraplength=680).pack(anchor="w", pady=(18, 12))
        ttk.Label(content, text="Enter an option number (1–4):").pack(anchor="w")
        self.answer_var = tk.StringVar()
        entry = ttk.Entry(content, textvariable=self.answer_var, width=10)
        entry.pack(anchor="w", pady=7)
        entry.bind("<Return>", lambda event: self.submit_answer())
        self.answer_error = ttk.Label(content, foreground="#b42318")
        self.answer_error.pack(anchor="w")
        for index, option in enumerate(self.current_choices, 1):
            ttk.Label(content, text="%d. %s" % (index, option), wraplength=680).pack(anchor="w", pady=4)
        ttk.Button(content, text="Submit answer", style="Accent.TButton", command=self.submit_answer).pack(anchor="w", pady=15)
        entry.focus_set()

    def submit_answer(self):
        if self.busy:
            return
        value = self.answer_var.get().strip()
        if value not in ("1", "2", "3", "4"):
            self.answer_error.config(text="Please enter a number from 1 to 4.")
            return
        self.busy = True
        try:
            item = self.daily_items[self.quiz_index]
            selected = int(value) - 1
            correct = self.current_choices[selected] == item["definition"]
            record_answer(self.db, self.username, item["term"], correct)
            if correct:
                self.quiz_score += 1
            else:
                self.quiz_records.append((self.quiz_index + 1, item["term"], selected + 1,
                                          self.current_choices[selected], self.current_choices.index(item["definition"]) + 1,
                                          item["definition"]))
            self.quiz_index += 1
            if self.quiz_index == len(self.daily_items):
                save_quiz(self.db, self.username, self.quiz_score, len(self.daily_items))
                self.show_result()
            else:
                self.show_question()
        finally:
            self.busy = False

    def show_result(self):
        score = self.quiz_score; total = len(self.daily_items)
        percent = round(score / total * 100)
        encouragement = "Excellent!" if score >= 8 else "Good job!" if score >= 5 else "Keep practicing!"
        _, content = self.page("Quiz result", "%s — %d/%d (%d%%)" % (encouragement, score, total, percent))
        self.header(content)
        ttk.Label(content, text="%d / %d" % (score, total), font=("TkDefaultFont", 34, "bold"), foreground=COLORS["emerald"]).pack(anchor="center", pady=(0, 8))
        ttk.Label(content, text="Incorrect answers", font=("TkDefaultFont", 14, "bold")).pack(anchor="w", pady=(3, 6))
        report = tk.Text(content, height=13, wrap="word", state="normal")
        scroll = ttk.Scrollbar(content, orient="vertical", command=report.yview); report.configure(yscrollcommand=scroll.set)
        report.pack(side="left", fill="both", expand=True); scroll.pack(side="right", fill="y")
        if not self.quiz_records:
            report.insert("end", "Perfect result! There are no incorrect answers.")
        else:
            for q, word, mine_n, mine, right_n, right in self.quiz_records:
                report.insert("end", "Question %d — %s\nYour answer: %d. %s\nCorrect answer: %d. %s\n\n" % (q, word, mine_n, mine, right_n, right))
        report.configure(state="disabled")
        ttk.Button(self.root, text="Back to menu", command=self.show_menu).pack(side="bottom", pady=10)

    def scrollable(self, parent):
        canvas = tk.Canvas(parent, highlightthickness=0)
        bar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        frame = ttk.Frame(canvas)
        window = canvas.create_window((0, 0), window=frame, anchor="nw")
        frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfigure(window, width=e.width))
        canvas.configure(yscrollcommand=bar.set)
        canvas.pack(side="left", fill="both", expand=True); bar.pack(side="right", fill="y")
        return frame

    def show_history(self):
        self.root.geometry("900x750")
        self.root.minsize(750, 650)
        outer, content = self.page("Score History", "Completed quizzes in chronological order; the chart is scored out of ten.")
        self.header(content)
        rows = self.db.execute("SELECT quiz_date,score,total FROM quiz_history WHERE username=? ORDER BY quiz_date,id", (self.username,)).fetchall()
        if not rows:
            ttk.Label(content, text="No completed quizzes yet.").pack(anchor="w", pady=20)
        else:
            chart_area = ttk.Frame(content)
            chart_area.pack(fill="both", expand=True)
            chart = tk.Canvas(chart_area, height=430, background=COLORS["card"], highlightthickness=0)
            xbar = ttk.Scrollbar(chart_area, orient="horizontal", command=chart.xview)
            chart.configure(xscrollcommand=xbar.set)
            chart.pack(side="top", fill="both", expand=True)
            xbar.pack(side="bottom", fill="x")
            left, right_pad, top, bottom_pad = 50, 25, 35, 55
            slot = 78
            plot_h = 205
            width = max(500, left + right_pad + slot * len(rows))
            chart.configure(scrollregion=(0, 0, width, top + plot_h + bottom_pad))
            for tick in range(11):
                y = top + plot_h - tick * plot_h / 10
                chart.create_line(left, y, width-right_pad, y, fill=COLORS["line"])
                chart.create_text(left-10, y, text=str(tick), anchor="e")
            chart.create_text((left+width-right_pad)/2, 12, text="Score out of ten", anchor="n")
            for i, (day, score, total) in enumerate(rows):
                center = left + slot*i + slot/2
                bar_h = (score / max(total, 1)) * plot_h
                chart.create_rectangle(center-20, top+plot_h-bar_h, center+20, top+plot_h, fill=COLORS["accent"], outline="")
                chart.create_text(center, top+plot_h-bar_h-10, text="%d/%d" % (score,total), anchor="s", font=("TkDefaultFont", 8))
                chart.create_text(center, top+plot_h+8, text=day, anchor="n", font=("TkDefaultFont", 8))
            ttk.Label(content, text="Chronological order: oldest quiz first").pack(anchor="w")
        footer = ttk.Frame(outer)
        footer.pack(side="bottom", fill="x", pady=(12, 6))
        tk.Button(footer, text="Back to Menu", command=self.show_menu,
                  font=("Segoe UI", 12, "bold"), bg="#0284c7", fg="white",
                  activebackground="#0369a1", activeforeground="white",
                  height=2, relief="flat", cursor="hand2").pack(fill="x", padx=4, pady=8)

    def show_learned(self):
        outer, content = self.page("Practiced Words", "Words with their latest recorded answer status.")
        self.header(content)
        rows = self.db.execute("""WITH statuses AS (
            SELECT word, 'Correct' AS status, updated_date AS status_date
            FROM learned_words WHERE username=?
            UNION ALL
            SELECT word, 'Needs review' AS status, date(review_date, '-1 day') AS status_date
            FROM mistakes WHERE username=?
        ), ranked AS (
            SELECT word, status, status_date,
                   ROW_NUMBER() OVER (PARTITION BY word ORDER BY status_date DESC, status DESC) AS rn
            FROM statuses
        )
        SELECT word, status, status_date FROM ranked WHERE rn=1 ORDER BY word""", (self.username, self.username)).fetchall()
        if not rows:
            ttk.Label(content, text="No practiced words recorded yet.").pack(anchor="w", pady=15)
        else:
            frame = self.scrollable(content)
            ttk.Label(frame, text="Word", font=("TkDefaultFont", 10, "bold")).grid(row=0, column=0, sticky="w", padx=6, pady=5)
            ttk.Label(frame, text="Persian meaning", font=("TkDefaultFont", 10, "bold")).grid(row=0, column=1, sticky="w", padx=6, pady=5)
            ttk.Label(frame, text="Status", font=("TkDefaultFont", 10, "bold")).grid(row=0, column=2, sticky="w", padx=6, pady=5)
            ttk.Label(frame, text="Date", font=("TkDefaultFont", 10, "bold")).grid(row=0, column=3, sticky="w", padx=6, pady=5)
            for row, (term, status, day) in enumerate(rows[:40], 1):
                item = BANK_BY_TERM.get(term)
                meaning = item["persian"] if item else "Vocabulary item"
                date_text = day or ""
                ttk.Label(frame, text=term).grid(row=row, column=0, sticky="w", padx=6, pady=4)
                ttk.Label(frame, text=meaning, wraplength=360).grid(row=row, column=1, sticky="w", padx=6, pady=4)
                ttk.Label(frame, text=status).grid(row=row, column=2, sticky="w", padx=6, pady=4)
                ttk.Label(frame, text=date_text).grid(row=row, column=3, sticky="w", padx=6, pady=4)
        # Add back button to the outer frame (footer area), not to root
        footer = ttk.Frame(outer)
        footer.pack(side="bottom", fill="x", pady=(12, 6))
        tk.Button(footer, text="Back to Menu", command=self.show_menu,
                  font=("Segoe UI", 12, "bold"), bg="#0284c7", fg="white",
                  activebackground="#0369a1", activeforeground="white",
                  height=2, relief="flat", cursor="hand2").pack(fill="x", padx=4, pady=8)

    def show_mistakes(self):
        outer, content = self.page("Review Mistakes", "Here are the words you got wrong, along with their correct definitions.")
        self.header(content)
        rows = self.db.execute("SELECT word,review_date FROM mistakes WHERE username=? ORDER BY review_date,word", (self.username,)).fetchall()
        if not rows:
            ttk.Label(content, text="🎉 No mistakes recorded yet! Great job!", font=("TkDefaultFont", 12)).pack(anchor="w", pady=15)
        else:
            frame = self.scrollable(content)
            ttk.Label(frame, text="Word", font=("TkDefaultFont", 10, "bold")).grid(row=0, column=0, sticky="w", padx=6, pady=5)
            ttk.Label(frame, text="Definition", font=("TkDefaultFont", 10, "bold")).grid(row=0, column=1, sticky="w", padx=6, pady=5)
            ttk.Label(frame, text="Persian", font=("TkDefaultFont", 10, "bold")).grid(row=0, column=2, sticky="w", padx=6, pady=5)
            
            for row, (term, day) in enumerate(rows, 1):
                item = BANK_BY_TERM.get(term)
                definition = item["definition"] if item else "Definition not found"
                persian = item["persian"] if item else "معنی یافت نشد"
                
                # Use grid for each column in the row
                ttk.Label(frame, text=term, font=("TkDefaultFont", 10, "bold")).grid(row=row, column=0, sticky="w", padx=6, pady=4)
                ttk.Label(frame, text=definition, wraplength=300, justify="left").grid(row=row, column=1, sticky="w", padx=6, pady=4)
                ttk.Label(frame, text=persian).grid(row=row, column=2, sticky="w", padx=6, pady=4)

        # Add back button to the outer frame (footer area), not to root
        footer = ttk.Frame(outer)
        footer.pack(side="bottom", fill="x", pady=(12, 6))
        tk.Button(footer, text="Back to Menu", command=self.show_menu,
                  font=("Segoe UI", 12, "bold"), bg="#0284c7", fg="white",
                  activebackground="#0369a1", activeforeground="white",
                  height=2, relief="flat", cursor="hand2").pack(fill="x", padx=4, pady=8)

    def close(self):
        try:
            self.db.close()
        finally:
            self.root.destroy()


def main():
    root = tk.Tk()
    CodeVocabApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
