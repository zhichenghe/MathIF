"""Extract the user-visible answer from a reasoning-model completion."""


def extract_final_answer(completion: str, delimiter: str = "</think>") -> str:
    # Some templates include the opening tag in the prompt, so a completion
    # can contain a closing tag without an opening tag.
    response = completion.rsplit(delimiter, 1)[-1] if delimiter else completion

    # An opening tag after the final closing delimiter indicates truncated
    # reasoning. Do not award correctness or instruction-following credit
    # for an answer that was never emitted to the user.
    if "<think>" in response:
        return ""

    if "<answer>" in response:
        response = response.split("<answer>", 1)[1]
    if "</answer>" in response:
        response = response.split("</answer>", 1)[0]
    return response
