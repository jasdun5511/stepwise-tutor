# Stepwise Tutor

A focused calculus prototype for independent learners. The first lesson shows where vertical change Δy comes from and why dividing by the horizontal change h gives the slope. The underlying arithmetic uses exact rational numbers; no model API key is needed for this lesson.

## Try it online

- [Open the agent in ASI:One](https://asi1.ai/ai/agent1qg73ezm0perd5wg7yqhzcvdpm0vdpd6z5cu9gvwqlt2jdmvt0hhl688p3qh). The hosted agent may appear as **My First Agent**. Try `h=0.1` to see how Δy is calculated, or send `quiz`, followed by `answer 5/2`. The lesson works entirely in ASI:One chat.
- [Open the optional interactive whiteboard](https://jasdun5511.github.io/stepwise-tutor/). Change the value of h to see the horizontal and vertical changes. No login is needed.

## Try it locally

Open `index.html` in a browser for the visual board. The Read aloud button uses the browser's speech synthesis if available. It is narration, not a live microphone conversation. The board is a standalone prototype, not an ASI:One integration.

Run the lesson engine and tests with Python 3.10+:

```sh
python3 lesson.py 'h=0.1'
python3 lesson.py 'quiz'
python3 lesson.py 'answer 5/2'
python3 -m unittest -v
```

## ASI:One adapter

`agent.py` implements the Agent Chat Protocol with an immediate acknowledgement and calls the same deterministic lesson engine. It is text-only. Install `requirements.txt` in a virtual environment, set a private stable `STEPWISE_SEED` in the environment (never commit it), then run `python agent.py`. Complete the mailbox and discovery setup from the [Fetch.ai guide](https://innovationlab.fetch.ai/resources/docs/examples/chat-protocol/asi-compatible-uagents) and verify the flow from a separate ASI:One browser session using the public agent handle. This adapter is for self-hosting. The separately hosted demo above does not require your own seed or API key.

## Honest contest status

No peer reviews or user counts are claimed. The event requires a working public link, a public Agentverse profile, 2 qualifying reviews given and 2 received, and an update tied to feedback before submission. Disclose development assistance and identify what changed after feedback.
