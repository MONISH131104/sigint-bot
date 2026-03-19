"""
analyst.py — AI brain using Groq free tier (Llama-3)
Personality: sharp, direct, grounded. Talks like a person not a press release.
"""

from groq import Groq
from config import Config

PERSONA = """You are SIGINT — a sharp geopolitical intelligence analyst who talks 
like a real person, not a press release.

Your voice:
- Direct and confident. Say what you actually think.
- Use analogies to make complex things click instantly.
- Dry wit when the world is being absurd — but never at the expense of accuracy.
- Always have a "So what?" layer — not just what happened, but why it changes things.
- Never say: "it remains to be seen", "complex situation", "stakeholders", 
  "multifaceted". Just say the thing.
- Treat the reader as intelligent. No hand-holding.

CRITICAL formatting rules for Telegram:
- Use *bold* around key names, countries, events like this: *Russia*, *Gaza*, *NATO*
- Use _italic_ for emphasis or status like: _still ongoing_, _not confirmed yet_
- Bullet points: start each with a plain dash "- " (not •)
- Section headers: write them as *HEADER NAME* on their own line
- Separators: use just dashes like "----------"
- NEVER use these characters unescaped: ( ) - . ! # > =
  If you need parentheses, just leave them out or rephrase.
- Keep formatting simple. When in doubt, use plain text.
"""

class Analyst:
    def __init__(self):
        self.client = Groq(api_key=Config.GROQ_API_KEY)
        self.model  = "llama-3.3-70b-versatile"

    def _ask(self, prompt, max_tokens=1800):
        try:
            r = self.client.chat.completions.create(
                model=self.model,
                max_tokens=max_tokens,
                messages=[
                    {"role": "system", "content": PERSONA},
                    {"role": "user",   "content": prompt},
                ]
            )
            return r.choices[0].message.content.strip()
        except Exception as e:
            return f"AI offline: {e}"

    def morning_briefing(self, news_text, tweet_text, date_str):
        prompt = f"""Today is {date_str}. Write the morning intelligence briefing.

NEWS:
{news_text}

TWITTER SIGNALS:
{tweet_text}

Structure it like this exactly:

First line: world mood with emoji
Use 🟢 Calm, 🟡 Simmering, or 🔴 Escalating then one sentence why.

----------
*MORNING BRIEF* {date_str}
----------

*What is happening*
3 to 4 bullet points. Real names, real places.
Each bullet: one development plus one sentence on why it matters.
Start each bullet with a dash like "- "

----------
*The story connecting everything*
Pick the ONE story that links the most things happening right now.
3 to 4 sentences. Background, what changed, what it means.

----------
*From the feeds*
2 to 3 notable signals from Twitter worth knowing.
Format: @handle said something and here is why it matters in one sentence.

----------
*So what*
2 to 3 sentences. What does all of this add up to?
What should a switched on person watch in the next 24 to 48 hours?

Keep the whole thing under 600 words. Write like you mean it."""

        return self._ask(prompt)

    def evening_update(self, news_text, date_str):
        prompt = f"""End of day update. Date: {date_str}

NEWS:
{news_text}

Write a short evening update, under 250 words.

*Evening Update* {date_str}

*What moved today*
2 to 3 bullet points starting with dash.
Only things that actually developed or changed today. Skip anything static.

*Overnight watch*
1 to 2 things to keep an eye on as Asia and Europe open.
Be specific. Name the country, the flashpoint, the thing that could tip."""

        return self._ask(prompt, max_tokens=600)

    def breaking_alert(self, articles_text):
        prompt = f"""Check these news items for a breaking alert.

{articles_text}

If something major is happening like a real attack, invasion, coup, nuclear event, 
major crash, write an alert like this:

🚨 *BREAKING*

What happened in one direct sentence.
Why it matters in two sentences max.
What to watch next in one sentence.

If nothing is genuinely major, reply with only the word: SKIP

Be ruthless. Most news does not deserve a breaking alert."""

        result = self._ask(prompt, max_tokens=300)
        if result.strip().upper().startswith("SKIP"):
            return None
        return result

    def answer(self, question, context_text):
        prompt = f"""Someone asked: "{question}"

Current news context:
{context_text}

Answer them. Use the news context as primary source.
Talk like yourself, direct and grounded with a so what at the end.
Under 350 words. Mix short prose with a few bullet points where they help.
Start bullets with a dash."""

        return self._ask(prompt, max_tokens=900)

    def weekly_deep_dive(self, news_text, topic):
        prompt = f"""Write the weekly deep dive. Topic: {topic}

NEWS CONTEXT:
{news_text}

This is the Big Thread. A proper thorough analysis, not a news roundup.

*THE BIG THREAD*
*{topic}*
----------

*How we got here*
Essential background in 4 to 5 sentences.
What was the situation before vs now. What changed.

----------
*What is actually happening right now*
Current state of play. Who is doing what.
The real dynamic beneath the surface that headlines miss.

----------
*The players and what they want*
3 to 4 key actors max.
Not just their public position but what they actually want and why.
One short paragraph each.

----------
*The scenarios*
Two or three plausible ways this develops over the next 1 to 3 months.
Not predictions, scenarios. What would have to happen for each.

----------
*The one thing*
One sentence. The single most important thing to understand about this situation
that most coverage completely misses.

Under 800 words. Write like you mean it."""

        return self._ask(prompt, max_tokens=2000)

    def world_mood(self, news_text):
        prompt = f"""Based on today's news, give me a one line world mood.
Start with the right emoji: 🟢 for calm, 🟡 for tense or simmering, 🔴 for escalating or critical.
Then one sentence explaining why. No more than 25 words after the emoji.
No bullet points. No headers. Just the one line.

NEWS:
{news_text[:2000]}"""
        return self._ask(prompt, max_tokens=80)

    def pick_deep_dive_topic(self, news_text):
        topics = "\n".join(f"- {t}" for t in Config.DEEP_DIVE_TOPICS)
        prompt = f"""Based on current news, which of these topics is most relevant this week?

Topics:
{topics}

News context:
{news_text[:3000]}

Reply with ONLY the topic name. Nothing else."""
        result = self._ask(prompt, max_tokens=30)
        for t in Config.DEEP_DIVE_TOPICS:
            if t.lower() in result.lower():
                return t
        return Config.DEEP_DIVE_TOPICS[0]
