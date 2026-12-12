![Abhilash Menon — Data and AI in life sciences](./chicago.png)

**Senior Manager, Data & Analytics** · Greater Chicago · [LinkedIn](https://www.linkedin.com/in/menonabhilash/) · [Research](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2371776)

I lead data operations and strategy for patient services. When a dashboard number changes, I want to know what happened to the people behind it. At home, I build software for questions like “Where did we put the ski goggles?”

<img src="./analytics.svg" alt="SQL, Python and Power BI" width="346"> <img src="./development.svg" alt="Azure, Google ADK and TypeScript" width="418">

## Selected projects

**[Smart Travel Concierge](https://github.com/abhilashsmenon/smart-travel-concierge)** · [Watch the demo](https://github.com/abhilashsmenon/smart-travel-concierge/blob/main/demo.gif)  
A travel agent that remembers preferences across sessions. Built with Google ADK and Vertex AI, it combines maps, weather and currency conversion in one conversation.

**[Where Is My Stuff?](https://github.com/abhilashsmenon/where-is-my-stuff)** · [Try the local demo](https://github.com/abhilashsmenon/where-is-my-stuff#try-the-demo)  
Move the blue suitcase to another room, then search for the gloves. The app shows the gloves’ new location without making you update each item in the suitcase.

**[Book Comeback Companion](https://github.com/abhilashsmenon/book-comeback-companion)** · [Reading setup](https://github.com/abhilashsmenon/book-comeback-companion#reading-flow-update)  
Pick up a book after weeks away. The app remembers the page and chapter and puts paused books first when you resume. An optional iPhone Shortcut starts a 15-minute reading session.

**[Family TV Launcher](https://github.com/abhilashsmenon/family-tv-launcher)** · [Customize the shortcuts](https://github.com/abhilashsmenon/family-tv-launcher#change-the-apps)  
I adapted an Android TV launcher so my family can reach our three favorite apps with a remote, without scrolling.

## Six first fills. Two different rates.

Ten people joined a patient support program. Six filled their first prescription within 30 days. Two of the four still waiting joined just last week. What rate should we report?

![Synthetic data. Six of ten enrollees have filled so far. Six of the eight with full follow-up filled within 30 days.](./first-fill.svg)

For a **30-day comparison**, I’d report **75%** (6 of 8) and show the two recent enrollments separately. For a snapshot of everyone enrolled so far, I’d report **60%** (6 of 10). The 15-point difference comes entirely from who we counted.

[Read the SQL](./first-fill.sql) · [Explore eight test cases](./test_first_fill.py)

<details>
<summary><strong>Run the example and check the assumptions</strong></summary>

Download this repository and run the following command from its root with Python 3.9 or newer. It uses the built-in SQLite module.

```sh
python test_first_fill.py
```

For a quick experiment, change the reporting date in the SQL file from `2026-04-30` to `2026-05-25` and run the SQL in a fresh SQLite session. Both rates become 60% because all ten people have now had 30 days of follow-up. The tests expect the original dates.

All records are fictional. This example assumes complete reporting through the cutoff and one enrollment per person. A fill records a dispensing event. It cannot establish whether someone took the medication.

</details>

## Research and credentials

I co-authored a [study of how Singapore’s bus network could use connected devices](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2371776), published in the *Asian Journal of Engineering Research* in 2013.

**Selected credentials**

- Claude Certified Associate – Foundations
- AWS Certified AI Practitioner
- Microsoft Certified: Azure Fundamentals
