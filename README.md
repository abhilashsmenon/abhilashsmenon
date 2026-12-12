# Abhilash Menon

**Senior Manager, Data & Analytics · Life Sciences**  
[LinkedIn](https://www.linkedin.com/in/menonabhilash/) · [My research on Singapore’s bus network](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2371776)

I lead data operations and strategy for patient services. At work, I help teams figure out what a change in a metric means. At home, I build apps for questions like “Where did we put the ski goggles?”

## Things I’ve built

**[Where Is My Stuff?](https://github.com/abhilashsmenon/where-is-my-stuff)** · TypeScript, Supabase  
Move a suitcase to another room and the location of everything inside it updates with it. Try moving the blue suitcase in the demo, then search for the gloves.

**[Smart Travel Concierge](https://github.com/abhilashsmenon/Geminiproject)** · Python, Google ADK, Vertex AI  
A travel agent that remembers preferences between sessions and brings weather, maps and currency conversion into the same conversation.

**[Book Comeback Companion](https://github.com/abhilashsmenon/Book-comeback-companion)** · TypeScript  
A bookmark, a short reading log and a 15-minute timer for picking up a book after weeks away. It works locally without an account.

**[A simpler Android TV launcher](https://github.com/abhilashsmenon/TV_Launcher_mini_project)** · Kotlin  
I adapted an Android TV launcher for my family. Our three most-used apps fit on one screen, so we can pick one with the remote without scrolling.

## Six first fills. Two different rates.

Ten people joined a patient support program. Six filled their first prescription within 30 days. Two of the four still waiting joined just last week. What rate should we report?

![Synthetic example. Six of ten enrollees have filled so far, or 60%. Among the eight with 30 days of follow-up, six filled within that window, or 75%.](./first-fill.svg)

For a **30-day comparison**, I’d report **75%** (6 of 8) and list the two recent enrollments separately. For a snapshot of everyone enrolled so far, I’d report **60%** (6 of 10). The 15-point gap comes entirely from who we counted.

[Read the SQL](./first-fill.sql) · [See the tests](./test_first_fill.py)

<details>
<summary><strong>Run the example and check the assumptions</strong></summary>

Download this repository and run the following command from its root with Python 3.9 or newer. It uses the built-in SQLite module.

```sh
python test_first_fill.py
```

For a quick experiment, change the reporting date in the SQL file from `2026-04-30` to `2026-05-25` and run the SQL in a fresh SQLite session. Both rates become 60% because all ten people have now had 30 days of follow-up. The tests expect the original dates.

All records are fictional. This example assumes complete reporting through the cutoff and one enrollment per person. A fill records a dispensing event. It cannot establish whether someone took the medication.

</details>
