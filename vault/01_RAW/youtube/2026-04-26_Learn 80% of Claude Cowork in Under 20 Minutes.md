---
title: "Learn 80% of Claude Cowork in Under 20 Minutes"
source: "https://www.youtube.com/watch?v=z9rdrNrkvDY"
channel: "Jeff Su"
duration: "18:54"
created: 2026-04-26
tags:
  - clippings
  - youtube
---
> [✅已索引] 2026-04-26 · 见 [[01_RAW索引]]

## Chapters

- [00:00](https://www.youtube.com/watch?v=z9rdrNrkvDY&t=0s) — Introduction to Claude Cowork
- [00:26](https://www.youtube.com/watch?v=z9rdrNrkvDY&t=26s) — 3 Biggest Differences: Claude Chat vs. Claude Cowork
- [03:40](https://www.youtube.com/watch?v=z9rdrNrkvDY&t=220s) — Claude Cowork: Essential Settings
- [06:53](https://www.youtube.com/watch?v=z9rdrNrkvDY&t=413s) — Capability #1: Local File Access
- [10:15](https://www.youtube.com/watch?v=z9rdrNrkvDY&t=615s) — Capability #2: Persistent Memory
- [14:06](https://www.youtube.com/watch?v=z9rdrNrkvDY&t=846s) — Capability #3: Access Tools via Connectors
- [17:19](https://www.youtube.com/watch?v=z9rdrNrkvDY&t=1039s) — Capability #4: Utilizing Claude Skills
- [23:47](https://www.youtube.com/watch?v=z9rdrNrkvDY&t=1427s) — Capability #5: Cowork Projects
- [25:40](https://www.youtube.com/watch?v=z9rdrNrkvDY&t=1540s) — Capability #6: Cowork + Browser Extension
- [27:26](https://www.youtube.com/watch?v=z9rdrNrkvDY&t=1646s) — Capability #7: Scheduled Tasks

## Transcript

[00:00] You're in the right place if you use Claude Chat every day, are intimidated by Claude Code, and know Cowork exists, but not why you need it.
[00:08] Because in this video, we're breaking down the seven core capabilities of Claude Cowork, each with real-world use cases, so that by the end, you know exactly what it can do and where it fits in your workflow.
[00:19] Quick heads up, I've been making AI videos for about three years now, and I've never felt this way about a single tool.
[00:25] Let's get started.
[00:26] Kicking things off with the three biggest differences between Claude Chat, the chatbot we're all very familiar with, and Claude Cowork, the native desktop app.
[00:34] First, while both Claude Chat and Cowork require an internet connection, Chat uploads files to the cloud, which limits you to 20 files per conversation and 30 megabytes per file.
[00:45] But since Cowork can access your local files, neither of those limitations apply.
[00:50] And so Cowork can easily handle more files with larger file sizes.
[00:54] On top of that, Cowork has a much larger context window, meaning you can do a lot more work before triggering the compacting conversation function, which is basically Claude summarizing your previous context to free up space, but potentially losing important details in the process.
[01:09] Difference number two. Claude Chat gives you a response in a chat window that you have to then copy, format, or download yourself.
[01:15] While Cowork actually does the work and delivers ready-to-use files directly in your folder.
[01:20] Spoiler alert, the final output isn't limited to just local files, since Cowork can connect to external platforms and produce polished pages in Notion directly, for example.
[01:33] But let's not get ahead of ourselves, we'll cover that later.
[01:35] Third, as a result of those first two differences, we need to prompt Cowork differently than Claude Chat.
[01:41] With Chat, we use task-first language, where we tell it what to do step-by-step.
[01:46] For example, "Review my raw thumbnail photos and recommend a naming convention and folder structure I should use."
[01:52] You get back a recommendation in text, and then you go do the work yourself.
[01:55] With Cowork, we use outcome-first language, where we define the end result, the constraints, and the quality bar.
[02:01] For example, "I have 15 raw thumbnail photos in this folder. I need them organized into subfolders by topic with descriptive filenames."
[02:07] You let Cowork run, and three minutes later, the work is done.
[02:11] If you're struggling with this, I've prepared a prompt template where you can just describe what you're trying to do, and it spits out a prompt that's optimized for Claude Cowork.
[02:19] Link down below.
[02:20] Now, let's go over a few essential settings so that Cowork is set up properly.
[02:24] First, make sure the Cowork tab is selected, and then under Settings, the first General tab here.
[02:31] This is where you'll find personal preferences that apply to both Claude Chat and Cowork.
[02:37] But if you go down to the Cowork tab, you'll be able to add instructions that apply to Cowork only.
[02:44] I've actually put together a starter pack of instructions beginners can just copy and paste immediately, out of the goodness of my heart, obviously, and not at all because I'm trying to build a parasocial relationship so that one day you'll buy my paid products.
[02:54] What? No, no, that's just obviously a joke.
[02:58] Anyway, these instructions are basically guardrails that stop Cowork from touching your files without asking, like before deleting, overwriting, or renaming any existing file, show me what will change and wait for confirmation.
[03:09] Think of these like training wheels on a bicycle, right? You can remove them as you get more experience with Cowork.
[03:14] Next, under Settings, Capabilities, enable both memory features.
[03:19] I leave location metadata off, like that's going to help with data privacy.
[03:22] Set tool access to load tools when needed, and enable all of these features down below.
[03:28] And finally, whether you're on Windows or Mac, head on over to your Documents folder and create a new subfolder called Cowork Playground, so that everything we do today is contained in that one folder, and your other files stay untouched.
[03:41] Now, when we open up a new conversation, point Cowork at your Playground folder by choosing the folder under Documents, Cowork Playground.
[03:50] And if this is the first time you're giving access, it will ask you for access, and you can click Always Allow.
[03:55] And just know that Cowork is very strict about file access.
[03:58] So, if you drag a file from your Downloads folder, for example, into Cowork, Cowork will be able to load it, but it can't read that file.
[04:07] So if you want to follow along today, make sure all your files are within the Playground folder.
[04:13] All right, capability number one. In plain English, Cowork can create, edit, and organize files directly on your computer.
[04:20] Diving right into an example, I've added a folder of over 100 receipts into the Playground folder that are a mix of PDFs and JPEGs.
[04:29] I tell Cowork, "Look, I need an expense report from the receipt photos in my receipts folder. Excel spreadsheet with date, vendor, category, amount, and a totals row. If anything's blurry or unclear, mark it VERIFY."
[04:42] Thanks to the starter pack instructions, Cowork first lists the steps it plans to take, waits for my confirmation, then reads every single image, extracts the relevant information, and outputs a formatted Excel file directly in my folder.
[04:57] And as you can see, there are also flagged rows for me to double-check.
[04:59] Now, is that possible in Claude Chat? Not really, because Chat has a 20-file limit per conversation, and we have more than 20 receipts, obviously.
[05:07] And even if we had fewer receipts, Chat would still only give us a spreadsheet in a chat window.
[05:11] We'd then have to download and like save somewhere else ourselves.
[05:15] Example two, I have a massive 400-plus megabyte PDF that I need broken into smaller chunks, so it's easier to upload onto AI tools.
[05:23] I can just tell Cowork, "I have a MASSIVE PDF. I need it broken into separate files, one per chapter or major section, with descriptive filenames so I can find what I need at a glance."
[05:35] And Cowork, unlike Chat, will identify natural section breaks, create all those individual files, and then save them all back in your folder.
[05:47] Example three, Notebook LM can create amazing PowerPoint presentations, but the slides are images that can't be edited.
[05:54] So we share the file with Cowork and say, "These slides aren't editable. Rebuild this as a clean, editable PowerPoint, same content, same slide order."
[06:00] And Cowork will first read all the slides to understand the underlying content before recreating the entire presentation with real text boxes you can actually modify.
[06:11] Although it's not perfect, as you can see here, it's better than just having static images.
[06:15] Persistent memory is the most important capability we're covering today, and it's only possible thanks to capability number one, Cowork having local file access.
[06:24] Let me explain with a silly example.
[06:26] If I go into Claude Chat, open personal preferences, and add, "Always address me as Heisenberg at the start of every conversation."
[06:32] I start a new chat, and Claude will always open with, "Hey Heisenberg!"
[06:37] Say my name. Heisenberg. You're goddamn right.
[06:42] That's technically persistent memory. You tell the AI something, and the AI remembers that thing in future conversations without you having to repeat yourself.
[06:51] But because Claude Chat's memory is stored online, there's a hard limit to how much it can hold.
[06:56] Cowork saves memory to actual files on your computer, meaning it can remember every decision you've asked it to hold, every preference you've set, for as long as you need.
[07:05] For example, if I ask Cowork, "How many newsletter editions have we produced together so far? Break it down by which app each edition covered."
[07:12] By the way, you should definitely sign up for my weekly newsletter if you haven't already.
[07:15] It'll load up the relevant context, tell me we've produced seven editions together, two for Gmail, two for Chrome, and so on and so forth.
[07:23] And remember, this was from a brand new session with no prior conversation.
[07:27] Here's a use case you can try yourself.
[07:29] I have a meeting transcript within a subfolder in Cowork Playground, and I say, "Summarize the meeting transcript. Limit to 200 words."
[07:37] And after it gives me that first output, let's say I don't like the structure of this, and I move the context up top, for example.
[07:47] Not that that's something I'd ever do because context always comes after.
[07:50] But I tell Cowork, "I've made some changes to your summary. Compare your version with mine and save those preferences in a visible root claude.md and memory.md file so you remember them next time."
[08:00] Cowork then reconciles the two versions, figures out what I changed, and most importantly, and I can't stress this enough, most importantly, it creates something called a claude.md and memory.md file.
[08:13] First, you can see that Cowork created these two files under your Playground root folder.
[08:20] How these work is more advanced than what we'll cover today, so I'll save that for the next video.
[08:24] For now, just know whenever you tell Cowork to remember something, it writes to those files.
[08:30] And the more it writes, the better Cowork gets at working the way you want it to.
[08:35] So keep those two files there.
[08:36] By the way, I recently revamped my free AI Toolkit from scratch.
[08:39] New tools, new workflows, new everything.
[08:41] So if you signed up for the original, this is a completely different experience.
[08:44] Link down below.
[08:45] Next up, connecting Cowork to tools.
[08:48] By default, Cowork can only see what's in your folder.
[08:50] Connectors let it reach into the tools you already use, like Gmail, Google Drive, or Notion, right?
[08:56] So it can read from them and work directly inside them.
[08:59] To set this up, click the Customize tab on the left, go to Connectors, click the plus icon, then Browse Connectors, and you can search for the tool that you use.
[09:09] At the very minimum, to follow along today, I recommend you connect Gmail, Google Calendar, Google Drive, and Notion if you use it.
[09:14] Once you've connected Gmail, you can tell Cowork something like, "I want you to understand my tone of voice. Go through my emails from the past month to extract my tone of voice and save those as writing style principles you can follow going forward."
[09:25] Cowork then proceeds to read through my emails, locates those with substantive writing, distills the patterns it sees, and presents them to me.
[09:34] And then saves them as writing style principles within the memory.md file so that next time, I when I draft an email, it remembers my tone of voice.
[09:43] Next example. Although my team and I take meeting notes in Notion, we use Google Gemini to auto-generate transcripts that are stored in Google Drive.
[09:53] So, if I were an anal, high-maintenance, unreasonable manager, which I'm not, I tell Cowork, "Hey, check the Gemini transcript against the meeting notes in Notion, and surface commitments that didn't make it into the notes."
[10:04] And Cowork will read both documents, compare what was said versus what was written, and surface the action items, the commitments that didn't make it into the notes page.
[10:16] This is an example of two connectors working together via Cowork.
[10:20] It pulls a transcript from Google Drive, pulls the meeting notes from Notion, cross-references them, and surfaces what fell through the cracks.
[10:28] By the way, if you can't find the tool you want under Connectors, you can add a custom connector through something called an MCP, which we're not covering today, but just know that option exists.
[10:39] All right, capability number four, Skills.
[10:42] Let's dive right into a simple example.
[10:43] I just asked Cowork to write something for me, and I want to clean up the output.
[10:47] So I run it through a prompt template I use all the time that makes any text more clear and concise.
[10:52] Cowork gives me a version two of the output.
[10:55] I like it, and now I can tell Cowork, "Hey, turn what you just did into a 'clear and concise' Skill."
[11:02] You can see that Cowork first runs its own Skill Creator skill for this task.
[11:06] Then it asks me a few clarifying questions.
[11:10] This skill should apply to any text. It should rewrite and provide the changelog so I can see what changed. And yes, let's skip the test cases.
[11:19] And Cowork proceeds to keep going.
[11:21] After receiving permission, Cowork creates the skill, and I can now just add the skill to my Cowork with just one click.
[11:30] And clicking the Manage pop-up on the top right lets me see all the skills I currently have access to.
[11:35] Now, the next time Claude gives me something and I say, "Make it more clear and concise," Cowork simply runs its last output through the skill we just created.
[11:44] So that was just a simple one-step skill, which honestly isn't that impressive, right?
[11:48] But the underlying concept is exactly the same for a weekly report that might take 10 steps from start to finish.
[11:55] You teach Cowork what to do, how many steps there are, and it repeats it every single time, which is a massive time-saver over the long run.
[12:02] Here's a more practical example.
[12:03] When I was at Google, different teams would send me their weekly updates in completely different formats, and I had to combine everything into one clean update for leadership.
[12:12] So, I share the raw updates from the three teams with Cowork and say, "Combine these three team updates into one formatted weekly marketing update I can send to leadership."
[12:20] After a few minutes, Cowork produces a first draft.
[12:24] And although it looks great, it's way too dense.
[12:27] So I give feedback, "Lead with three top-line metrics across all teams. Then give me three highlights and three lowlights. Keep it within 300 words."
[12:34] Cowork revises, but gives me the output in chat.
[12:38] So, just for fun, I ask for a PDF format.
[12:41] And after a few more minutes, Cowork gives me the report in PDF, and the structure is exactly what I wanted.
[12:49] So I can finally tell Cowork, "Now go back through our conversation and create a 'weekly report' skill that captures this entire workflow."
[12:55] After asking me a few clarifying questions, Cowork summarizes my request, asks for permissions again, then spends a few minutes creating the skill and running tests with hypothetical scenarios.
[13:07] Once that's all done, Cowork tells me I need to install the skill manually, almost like I planned for this to happen.
[13:13] So I head on over to Customize, Skills, plus icon, Upload a Skill, find the skill.md file that Cowork generated, and boom, we now have a weekly report skill.
[13:24] Three more things you need to know about skills.
[13:26] First, to create your own skill, head on over to Customize, Skills, and make sure the Skill Creator by Anthropic skill is enabled.
[13:35] And while there are websites that offer skill templates, I highly recommend creating the first few yourself to get a hang of creating skills from scratch.
[13:45] Second, you can update a skill anytime by telling Cowork which skill to change, what to change about that skill, and granting permission for the change.
[13:54] But after it recreates it, you need to click Copy again to overwrite the previous version.
[14:00] I'd also recommend backing up your skills to Google Drive, because if you move to a new computer, skills do not transfer over.
[14:07] Third, under the Customize option, Skills tab, you'll see if you click plus, there's an option to create a skill with Claude.
[14:14] I do not recommend doing this, because it's much more effective for you to actually just go through the actual workflow first, go through that back-and-forth process, then reverse engineer the skill at the end, like I showed you earlier today.
[14:27] Moving on, at the risk of massively oversimplifying, Cowork Projects and Claude Chat projects are basically the same thing, except Cowork Projects come with all the capabilities we've already covered: local file access, persistent memory, connectors, skills, all of it.
[14:41] But there is one thing worth calling out. Cowork Projects can write to their own knowledge files directly, unlike Claude Chat projects.
[14:48] Here's what I mean. I have a Claude Chat project called Clarity Partner that helps me make my writing more articulate.
[14:53] After a session where we go back and forth on a piece of writing, Claude learns something new about my style, and I want to save that as a permanent principle so it remembers next time.
[15:02] In a Chat project, after I ask Claude to codify our learnings, Claude is able to generate an updated knowledge file for me.
[15:09] And while I am able to add this to the project as a knowledge file in one click, I still have to manually delete the old file from the project settings.
[15:19] In Cowork, I can just say something like, "Codify this principle under the Clarity Partner project. Like when I'm explaining a concept, always start with an example first."
[15:26] And Cowork writes it directly to the instruction file without me having to do anything.
[15:32] If you're watching this and thinking, "I want a system like this for my own work," I'm actually building a course that walks you through exactly that, step-by-step.
[15:38] I'll leave a link to the waitlist down below.
[15:40] So, ironically, this next capability also highlights one of Cowork's biggest weaknesses.
[15:45] The capability itself is simple. If you have the Claude extension installed on your browser, Cowork can theoretically hand off tasks to the browser extension.
[15:54] I say theoretically because I simply can't recommend the extension right now for three practical reasons.
[16:00] First, it's slow as f***, since most interactions require a screenshot sent back to Cowork before it decides what to do next.
[16:07] Second, it's unreliable. There were many times where it just stopped halfway through a task without finishing.
[16:14] Talk about being blue-balled by Claude.
[16:15] Third, it burns through your usage because it overthinks every step, since it has to be super careful when controlling your browser.
[16:22] Coming back to the weakness I mentioned earlier, while both Claude Chat and Cowork can search the web, Claude Chat gives us a lot more control.
[16:30] We can force web search, enable or disable, and we can even enable or disable this mid-conversation.
[16:36] With Cowork, you can't force a web search, and it often falls back on the browser extension.
[16:40] And given how unreliable the extension is right now, that's a real limitation.
[16:45] To be clear, scheduled tasks aren't new. Gemini and ChatGPT have had this feature for a while now, but I found that only Claude Cowork's scheduled tasks work flawlessly, and it's because of the capabilities we've just covered.
[16:58] Diving into an example, let's open up Scheduled Tasks and click into this Morning Inbox Triage task that runs every day at 6:00 AM.
[17:06] It produces a report and draft replies for all my emails.
[17:10] Let's actually just open up an example to show you.
[17:14] And because of how I set this up, the report and the draft replies are basically flawless.
[17:21] So let me walk you through how this works.
[17:22] First, long-time viewers know I teach my Inbox Zero workflow in the Workspace Academy course, and Cowork took that Inbox Zero workflow and distilled a set of rules to follow.
[17:32] And thanks to capability number one, local file access, it saved those rules in a Markdown document, as you can see here.
[17:40] Inbox Zero Triage Workflow, and these are the instructions.
[17:45] Second, since Cowork is connected to Gmail through the Connectors feature, capability number three, it's able to read all my emails, right?
[17:54] Map them against my Inbox Zero rules and what it knows about me to draft contextually relevant replies.
[18:02] But this did not work so well at the beginning.
[18:04] For the first week or so, I had to give feedback to Cowork on how I would have rephrased certain emails.
[18:10] And thanks to persistent memory, capability number two, Cowork remembers those corrections and now triages my inbox the way I would.
[18:18] And this does require some setup.
[18:20] In my actual Cowork folder, I have an Email HQ subfolder, and here, you can see within the claude.md file, I have my Inbox Zero Triage Workflow, right?
[18:30] And within the memory.md file right over here, it remembers the feedback I've given it, for example, how I like my how I like to sign off in my email signature, right?
[18:40] So this represents weeks of feedback and context and basically learning, so to speak.
[18:45] I know that looked intimidating, but don't worry, I'm going to dive much deeper in future videos.
[18:50] So, see you soon, and in the meantime, have a great one.
