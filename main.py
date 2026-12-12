"""One star from the packet that was never meant to be dinner.

Written for the make.fun bounty Your Instant Noodles' One-Line
Yelp Review of Your Life Choices, this program speaks as a
single pack of instant noodles boiled at 2:47 a.m. for the
third time this week. The review keeps the details of that
particular night in frame: Tuesday's unwashed mug, an
assignment due at nine, and a cook who keeps calling this
a meal plan. The turn at the end is the packet's own verdict:
it is not dinner at all, it is the deadline itself, dressed
up in seasoning so it can be swallowed one forkful at a time.
"""

from pathlib import Path

ENTRY = "★☆☆☆☆ One star: third packet this week, boiled at 2:47 a.m. in Tuesday's unwashed mug over an assignment due at nine — I'm not dinner, I'm the deadline wearing seasoning."


def packet_speaks_in_first_person(text: str) -> bool:
    """Confirm the noodles themselves are doing the reviewing.

    The judge wants the packet's voice, not a human narrator
    describing a snack, so this helper requires the first
    person contraction I'm to appear twice: once claiming
    what the packet is not, and once naming what it really is.
    """
    return text.count("I'm") == 2


def star_rating_is_worked_in(text: str) -> bool:
    """Confirm a Yelp-style star rating opens the review.

    A review without stars is just a complaint, so this
    helper insists the line starts with the star glyphs and
    then spells the rating out in words as One star, keeping
    the rating inside the packet's voice rather than a header.
    """
    return text.startswith("★☆☆☆☆ One star:")


def night_details_are_specific(text: str) -> bool:
    """Confirm the sharp details from that one night are present.

    Generic tired jokes lose to specific ones, so this helper
    checks for the exact hour, the third packet this week,
    Tuesday's unwashed mug, and the assignment due at nine.
    Each detail is a fact only this packet could report.
    """
    details = ("2:47 a.m.", "third packet this week", "Tuesday's unwashed mug", "assignment due at nine")
    return all(detail in text for detail in details)


def line_fits_limit(text: str) -> bool:
    """Check the whole entry stays within 199 characters.

    The bounty caps one line at 199 characters, so this
    helper rejects any line break, trims nothing silently,
    and counts every character including the star glyphs
    and the em dash before the closing verdict lands.
    """
    stripped = text.strip()
    return "\n" not in stripped and 1 <= len(stripped) <= 199


def not_dinner_claim_is_present(text: str) -> bool:
    """Confirm the packet denies being dinner before the twist.

    The turn only lands if the denial comes first, so this
    helper checks the exact phrase I'm not dinner appears
    before the final image, setting up the redefinition of
    the packet as the deadline itself in seasoning.
    """
    return "I'm not dinner" in text and text.index("I'm not dinner") < text.index("the deadline wearing seasoning")


def payoff_arrives_last(text: str) -> bool:
    """Confirm the funniest clause is saved for the ending.

    The joke should build rather than pile up, so this
    helper requires the deadline wearing seasoning image
    to close the line, turning the earlier complaints into
    a single consequence instead of unrelated gags.
    """
    return text.rstrip().endswith("the deadline wearing seasoning.")


def main() -> None:
    assert packet_speaks_in_first_person(ENTRY), "the packet must speak in first person twice"
    assert star_rating_is_worked_in(ENTRY), "a star rating must open the review in voice"
    assert night_details_are_specific(ENTRY), "the specific details of that night must be present"
    assert line_fits_limit(ENTRY), "one line, at most 199 characters"
    assert not_dinner_claim_is_present(ENTRY), "the not-dinner denial must precede the twist"
    assert payoff_arrives_last(ENTRY), "the payoff image must close the line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
