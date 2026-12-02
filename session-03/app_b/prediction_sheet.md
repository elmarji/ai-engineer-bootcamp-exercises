# App B prediction sheet: Sage

Name:

**Predict before you run, so the run can prove you wrong.** A wrong prediction is a good result on this sheet, as long as you find the line you misread.

## How this works

1. **Read and predict (12 minutes).** Open the files in `session-03/app_b`: start with `README.md`, then `settings.json`, `main.py`, `model.py` and `storage.py`. Write an answer on every "My prediction" line. Do not run the app yet, and do not ask an assistant.
2. **Compare (6 minutes).** Your instructor names two questions. Share your predictions for those.
3. **Run and score (12 minutes).** For each question, follow "How to check". Fill in "What happened" and "The line that explains it".

To run the app, type these two lines in the terminal:

```
cd session-03/app_b
python main.py
```

## Scoring

| For each question | Points |
| --- | --- |
| You wrote a prediction before running, and you checked it | 1 |
| You named the file and line that explains what happened | +2 |
| Your prediction was right | +1 |

A wrong prediction with the line named (3 points) beats a lucky guess (2 points). Aim for all six, each with its line named.

## 1. The empty message

You start the app and press Enter without typing anything. What appears on the screen? Is anything sent to the model?

- My prediction: User will be asked to type a message first
- How to check: Run `python main.py`. Press Enter with nothing typed. Then type `quit`.
- What happened: it insistented for a message
- The line that explains it (file and line number):

## 2. The eighth turn

You send eight messages in one chat. On the eighth, how many messages in total does the app send to the model? Write a number.

- My prediction: depends on how many messages are sent and then it adds them up
- How to check: Run the app and send eight short messages (one word each is fine). After the eighth reply, read the line in square brackets: `[turn 8: sent ... messages, ...]`.
- What happened: it sums up all my messages total and the token amounts
- The line that explains it (file and line number):

## 3. What is saved, and when

What file does the app create? What is inside it? At what moment is it written? Is anything written when you quit?

- My prediction: it creates a flat file to store all the conversations 
- How to check: Run the app and type `quit` straight away. Look in the `app_b` folder: is there anything new? Run it again, send one message, and look again. Open the new file. Type `quit` and see whether the file changed.
- What happened: it creates a new file for every conversation 
- The line that explains it (file and line number):

## 4. Where the personality comes from

Sage sounds encouraging. Which file and line would you change to make Sage sarcastic? Which lines of code turn that setting into the instructions the model receives?

- My prediction: setting .json file as its where the definition are made about the role and personality 
- How to check: Make your change, save the file, run the app, and send a message. Then put the file back the way it was (Ctrl+Z, or Cmd+Z on a Mac) and save.
- What happened: the responses tone changed 
- The line that explains it (file and line number):

## 5. A missing setting

In `settings.json`, line 16, change `"temperature"` to `"temperatur"`. The setting the code looks for is now missing. You run the app and send a message. What happens?

- My prediction:the response are direct
- How to check: Make the change, save, run the app, and send a message. Then undo the change and save.
- What happened: it worked and it became generic 
- The line that explains it (file and line number):

## 6. Another missing setting

In `settings.json`, line 6, change `"tone"` to `"tonee"`. You run the app and send a message. What happens? Is it the same as question 5?

- My prediction: I thought it would change the tone
- How to check: Make the change, save, run the app, and send two messages. Type `quit`. Then undo the change and save.
- What happened: I never rescieved the response
- The line that explains it (file and line number):

## My score

Total: _24__ out of 24

## Part 2: Verdict (after the debrief)

Would you trust this app, fix it, or throw it out? Give two reasons, each with a file and a line number.

- My verdict:
- Reason 1 (file and line):
- Reason 2 (file and line):

## Part 3: The fix (studio)

You direct an assistant to fix one problem in `model.py`, then check its work.

- What I asked (paste your message to the assistant):
- What changed (which lines, in your own words):
- What I predicted would happen when I ran it:
- What happened:

## Hand it in

1. Click the Source Control icon on the left side of the editor.
2. Type a short message, such as "Session 3 prediction sheet".
3. Click **Commit**, then **Sync Changes**.
4. Post the link to your fork in Discord.
