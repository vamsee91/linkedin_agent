# LinkedIn Posting Agent (Starter)

This project gives you a safe agent workflow to post on LinkedIn:

1. Generate a draft from a topic.
2. Review/approve it.
3. Publish with your LinkedIn access token.

## Important constraints

- LinkedIn posting on behalf of a user requires a LinkedIn app and valid permissions.
- API products and permissions vary by account/app status. Verify your app has the scopes required for member posting.
- Start with manual approval before publishing; do not auto-post until you're confident in output quality.

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy env template and fill values:

```bash
cp .env.example .env
```

4. Set at least:
- `OPENAI_API_KEY`
- `LINKEDIN_ACCESS_TOKEN`
- `LINKEDIN_PERSON_URN` (optional if `/v2/me` works with your token)

## Usage

Generate a draft:

```bash
python -m linkedin_agent.main draft --topic "How I use AI for weekly planning"
```

List drafts:

```bash
python -m linkedin_agent.main list
```

Approve a draft:

```bash
python -m linkedin_agent.main approve --id 1
```

Publish an approved draft:

```bash
python -m linkedin_agent.main publish --id 1
```

Publish directly without approval (not recommended):

```bash
python -m linkedin_agent.main publish --id 1 --force
```

## Optional automation

Use cron/CI to run draft generation daily, then keep publishing manual.

Example cron (weekdays at 8:30 AM):

```cron
30 8 * * 1-5 /path/to/venv/bin/python -m linkedin_agent.main draft --topic "One practical insight from this week"
```

## Next improvements

- Add OAuth refresh flow and token rotation.
- Add style memory from your previous posts.
- Add dry-run quality checks (length, banned phrases, hashtag policy).
- Add analytics pullback to learn what performs best.
