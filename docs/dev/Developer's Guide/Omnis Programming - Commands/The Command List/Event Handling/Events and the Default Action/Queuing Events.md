# SNA Do Not Perform Default Action

The commands `SNA remain on current field` and `SNA do not perform default action` do exactly the same thing; that is, they both swallow the last event and prevent any action taking place as a result of it. Please refer to the Omnis Reference manual for more information regarding SNA commands.

**Note:** For tabbing between table fields and lines, you are almost always better off using a `Queue tab` command instead of an `SNA perform a tab` command.

## Queuing Events

Events happen as a series, not singly, one at a time. Omnis thus doesn't just deal with one event at a time; it has a queue of events, a list of events in first-come, first-served order. You can use the `Queue` commands to add one or more events to the end of the queue. After Omnis finishes the current iteration of the event loop, it processes the next event in the queue.

To compare this with the `SNA` commands: `SNA` commands replace the current event with another event, while the `Queue` commands add another event without replacing the current one. One use of the `Queue` commands is to simulate user actions such as keypresses or pushbuttons.

Available `Queue` commands:
- `Queue bring to top`
- `Queue close`
- `Queue cancel`
- `Queue set current field`
- `Queue click`