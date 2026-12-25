# Download a file only when it changed: HTTP 304 with curl

You'll run a small web server on your own machine, download a file from it, then ask for it
again in a way that costs zero bytes. Browsers, CDNs and package managers all do this. By the
end you'll know which header makes it work, and how it can quietly serve you an old file.

**Level:** working. Ask for a deeper or lighter version of any step if it's not the right fit.

**How this guide works**

- **Your folder:** `~/labs/http-304`. You write everything there.
- **Answer key:** none. Hints and answers are folded under ▶ so you only open them when stuck.
- **Each step:** predict before you run, check the result, then break something on purpose.
- **Your answers:** write them in `notes.md` under each step's heading, then say "check my
  answers" (or "check Step 3").
- **Time:** roughly 30 minutes. Steps are checkpoints, so you can stop after any of them.
- **Easier to read:** open [`GUIDE.html`](GUIDE.html) in a browser. Hover or tap a dotted
  term, even inside a command, to see what it means.

**By the end you can:**

- explain what a 304 response is, and what it leaves out
- make a conditional request by hand and read the server's answer
- show a case where the server says "not modified" about a file that did change
- set up a repeat download that only transfers new versions

---

## Decisions this guide makes

**1. Python's built-in server, not nginx.** There's nothing to install or configure. It gives
up `ETag`, the more precise way to check for changes, because this server doesn't send one.
Step 3 shows why that matters.

**2. Dates before ETags.** `Last-Modified` is easy to read and to fake, so you can see the
mechanism. Real servers usually send both.

## Step 0: Before you start

1. **Python and curl.** On Windows, use Git Bash for this lab. If `python` isn't found, use
   `python3`.

   ```bash
   python --version
   curl --version
   ```

   **Checked 2026-12-26:** Python 3.14.7 and curl 8.21.0. Python needs to be 3.7 or newer;
   older versions ignore the header this lab is about.

2. **Make the folder and a 12,000-byte file:**

   ```bash
   mkdir -p ~/labs/http-304 && cd ~/labs/http-304
   for i in $(seq 1000); do echo "hello cache"; done > notes.txt
   ```

3. **Start the server** in a second terminal, in the same folder. Leave it running.

   ```bash
   python -m http.server 8000 --bind 127.0.0.1
   ```

   `--bind 127.0.0.1` keeps it reachable from your machine only.

## Step 1: See what the server tells you about a file

**Goal:** find the piece of information that makes "has it changed?" answerable.

**Do:** ask for the headers only.

```bash
curl -sI http://127.0.0.1:8000/notes.txt
```

**Predict:** before you run it, which header could you use later to ask whether the file
changed? Is it about the file, or about this response?

**Check:** your dates will differ.

```text
HTTP/1.0 200 OK
Server: SimpleHTTP/0.6 Python/3.14.7
Date: Fri, 25 Dec 2026 19:22:54 GMT
Content-type: text/plain
Content-Length: 12000
Last-Modified: Fri, 25 Dec 2026 19:22:51 GMT
```

> **Learn:**
>
> - `Date` is when the server answered. `Last-Modified` is when the file last changed. Here
>   they're three seconds apart, because the file was made just before the request.
> - This server gets `Last-Modified` from the file's modified time on disk. It doesn't look
>   at the contents.
> - HTTP dates only go down to whole seconds.

**Break it:** ask for a file that isn't there: `curl -sI http://127.0.0.1:8000/nope.txt`.
Expect `404 File not found` and no `Last-Modified`: with no file, there's no date to send.
Nothing to put back.

**Explain it back**

1. Why is `Date` useless for deciding whether to download the file again?

<details><summary>▶ Answers</summary>

1. It changes with every response, even when the file doesn't. Only `Last-Modified` describes
   the file.
</details>

## Step 2: Ask "only if it's newer"

**Goal:** make a conditional request by hand, so you see that it's only one extra header.

**Do:** save the server's date, then send it back with the next request.

```bash
since=$(curl -sI http://127.0.0.1:8000/notes.txt | tr -d '\r' | sed -n 's/^Last-Modified: //p')
echo "$since"
```

**Predict:** the first request below is plain, the second sends the date. What status code and
how many bytes will each one get?

```bash
curl -s -o /dev/null -w '%{http_code} %{size_download} bytes\n' http://127.0.0.1:8000/notes.txt
curl -s -o /dev/null -w '%{http_code} %{size_download} bytes\n' \
  -H "If-Modified-Since: $since" http://127.0.0.1:8000/notes.txt
```

**Check:**

```text
200 12000 bytes
304 0 bytes
```

If the second line says 200, run `echo "$since"`. An empty value means the first command
didn't find the header.

> **Learn:**
>
> - `If-Modified-Since` turns a normal GET into a question: "send it only if it changed after
>   this date".
> - 304 Not Modified means "use the copy you have". It has headers but no body, so the
>   12,000 bytes are never sent.
> - The request still makes the full trip to the server. A 304 saves bytes, not the round
>   trip.

**Break it:** send a date the server can't read.

```bash
curl -s -o /dev/null -w '%{http_code} %{size_download} bytes\n' \
  -H "If-Modified-Since: yesterday" http://127.0.0.1:8000/notes.txt
```

Expect `200 12000 bytes`, not an error. The spec says to ignore an invalid date, so a typo here
fails silently: everything works, but you pay for the full download every time.

**Explain it back**

1. Your site has a slow connection to a server far away. Will 304s fix slow page loads?
2. How would you notice that a client is sending a broken date?

<details><summary>▶ Answers</summary>

1. Only partly. They remove the download, but each file still costs a round trip. To skip the
   trip, the browser has to be told it can reuse its copy without asking (`Cache-Control`).
2. Not from errors, because there are none. The server's log shows 200 for repeat requests
   where you'd expect 304.
</details>

## Step 3: Make the server wrong

**Goal:** see that 304 means "the date didn't move", which isn't the same as "the file didn't
change".

**Do:** add a line to the file, then put its old modified time back. Some deploy and backup
tools do this by accident when they preserve or reset file times.

```bash
touch -r notes.txt stamp
echo "new line" >> notes.txt
touch -r stamp notes.txt
wc -c notes.txt
```

**Predict:** the file is now 12,009 bytes. What will the server answer to the same conditional
request?

```bash
curl -s -o /dev/null -w '%{http_code} %{size_download} bytes\n' \
  -H "If-Modified-Since: $since" http://127.0.0.1:8000/notes.txt
```

**Check:** `304 0 bytes`. The server says nothing changed, and it's wrong. Anyone with an old
copy keeps it.

> **Learn:**
>
> - The server compared two dates. It never looked at the contents.
> - `ETag` exists for this. It's a label for one exact version of the file, often made from
>   its contents, and the client sends it back in `If-None-Match`.
> - When a request has both headers, a server that supports ETags must go by the ETag and
>   ignore the date.

**Put it back:** give the file a current date, then ask again.

```bash
touch notes.txt
curl -s -o /dev/null -w '%{http_code} %{size_download} bytes\n' \
  -H "If-Modified-Since: $since" http://127.0.0.1:8000/notes.txt
```

Expect `200 12009 bytes`.

**Explain it back**

1. After a deploy, some users still see the old CSS, and the log shows 304s for it. What would
   you check first?

<details><summary>▶ Answers</summary>

1. The file's modified time on the server. If the deploy gave the new file the same date as
   the old one, or an earlier one, the server keeps answering 304. Sending an `ETag` made from
   the contents, or putting a version in the file name, fixes it for good.
</details>

## Step 4 (faded): Let curl do it

**Goal:** a single download command you can run every hour that only transfers new versions.

**Constraints:** save to `copy.txt`. No date typed by hand. Running it twice in a row must
print a 200, then a 304. Find the options in `curl --help all`.

| Setting | Value | Why |
|---|---|---|
| Where to save | ? | You need a copy to compare against next time |
| Keep the server's date on the copy | ? | So the copy carries the server's date, not your clock's |
| Send that date with the request | ? | Turns the download into a conditional one |

<details><summary>▶ Hint: curl warns about a file that isn't there</summary>

On the first run there's no `copy.txt` to take a date from. curl prints a warning at most, and
downloads the file normally.
</details>

<details><summary>▶ Answer</summary>

| Setting | Value | Why |
|---|---|---|
| Where to save | `-o copy.txt` | You need a copy to compare against next time |
| Keep the server's date on the copy | `-R` | So the copy carries the server's date, not your clock's |
| Send that date with the request | `-z copy.txt` | Turns the download into a conditional one |

```bash
curl -s -R -o copy.txt -z copy.txt \
  -w '%{http_code} %{size_download} bytes\n' http://127.0.0.1:8000/notes.txt
```

</details>

**Predict:** on the second run nothing is downloaded. Will `copy.txt` be left alone, or
emptied?

**Check:** `200 12009 bytes`, then `304 0 bytes`. `wc -c copy.txt` still says 12009: curl
leaves the file alone on a 304.

**Break it:** leave out `-z copy.txt` and run it twice. Expect `200 12009 bytes` both times,
because nothing tells the server what you already have. Put it back by adding `-z` again.

**Explain it back**

1. Where does this command keep its memory of the last download?

<details><summary>▶ Answers</summary>

1. In the modified time of `copy.txt`. `-R` writes the server's date there, and `-z` reads it
   back on the next run.
</details>

---

## Done when

Run the autograder from your lab folder, with the server still running:
`bash <this guide's folder>/scripts/verify.sh`. Every line should say PASS; a FAIL names the
step to revisit.

- [ ] The autograder says `3 of 3 passed`
- [ ] You can say, without looking, why Step 3's 304 was wrong

Then stop the server with Ctrl+C.

## If something goes wrong

| Symptom | Likely cause |
|---|---|
| `curl` prints nothing and the code is `000` | The server isn't running, or it's on another port (Step 0) |
| `Address already in use` when starting the server | Something else has port 8000. Use another port, and change it in every command |
| Step 2 gives 200 twice | `$since` is empty, or you opened a new terminal after setting it |
| 404 for `notes.txt` | The server was started in a different folder (Step 0) |

## Glossary

| Term | Meaning |
|---|---|
| `304` | "Not Modified": your copy is still good, so the server sends headers and no body |
| `Last-Modified` | Response header with the date the file last changed, in whole seconds |
| `If-Modified-Since` | Request header: send the file only if it changed after this date |
| `ETag` | Response header: a label for one exact version of a file, often made from its contents |
| `If-None-Match` | Request header that sends an ETag back: send the file only if its label is different now |
| `Cache-Control` | Response header that says how long a copy can be reused without asking the server |
| conditional request | A request the server fully answers only if a condition holds, such as "changed since this date" |
| round trip | One message to the server and its answer back. Distance sets its cost, not file size |
| `--bind` | Which network address the server listens on. `127.0.0.1` means this machine only |
| `-sI` | `-s` hides the progress bar; `-I` asks for the headers only |
| `-w` | Prints details after the transfer, such as the status code and bytes received |
| `-R` | Gives the saved file the server's `Last-Modified` date instead of the current time |
| `-z` | Sends a date with the request. Given a file name, it uses that file's modified time |
| `touch -r` | Copies another file's modified time instead of using the current time |

## Sources (checked 2026-12-26)

- Steps 1 and 2: [Python `http.server`](https://docs.python.org/3/library/http.server.html): sends `Last-Modified`, and answers `If-Modified-Since` since Python 3.7
- Step 2: [RFC 9110, 13.1.3 If-Modified-Since](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.3): an invalid date must be ignored
- Step 3: [RFC 9110, 13.1.2 If-None-Match](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.2) and [8.8.3 ETag](https://www.rfc-editor.org/rfc/rfc9110.html#section-8.8.3): how ETags are compared, and that they win over dates
- Step 4: [curl manual](https://curl.se/docs/manpage.html): `-R`, `-w` and `-z`
- Background: [MDN, Conditional requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Conditional_requests)
