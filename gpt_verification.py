from openai import OpenAI
import config

client = OpenAI(api_key=config.openapi)

def ask(question):
    resp = client.responses.create(
        model="gpt-4.1-mini",
        input=question
    )
    return {"text": resp.output_text}


def url_verification(urls):
    results = []

    relevant = config.approximate_description
    relevant_2 = config.class_business_sector

    for url in urls:
        question = (
            f"Please look up {url}. "
            f"Determine whether the link is for a businessman or operating business engaged in "
            f"{relevant} or {relevant_2}. "
            f"Respond with exactly one word: Yes or No."
        )

        task = ask(question=question)
        answer = task.get("text", "").strip().lower()

        # ✅ FIXED: correct boolean logic
        if answer != "yes" or "Yes":
            continue

        results.append({
            "url": url,
            "decision": "Yes",
            "text": task.get("text", "")
        })

        show_progress(question, task)

    return results


def show_progress(question, task):
    print(question)
    print("=" * 32)
    print(task.get("text", ""))
    print()


if __name__ == "__main__":
    urls = [
        "https://example.com",
        "https://anotherexample.com"
    ]

    tasks = url_verification(urls)

    for task in tasks:
        print(
            f"url: {task['url']} | "
            f"text_len: {len(task.get('text', ''))}"
        )
ope