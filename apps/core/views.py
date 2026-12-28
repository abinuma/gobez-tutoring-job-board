from django.shortcuts import render
from django.views.decorators.cache import cache_page


@cache_page(300)
def home(request):
    return render(request, "core/home.html")


def faq(request):
    return render(request, "core/faq.html")


def text_page(request, page):
    pages = {
        "about": {
            "title": "About Gobez",
            "intro": (
                "Gobez helps qualified tutors find clear, trustworthy tutoring opportunities "
                "across Ethiopia."
            ),
            "heading": "A simpler path from teaching skills to the right family",
            "body": (
                "We make tutoring work easier to discover and evaluate. Tutors can create "
                "one profile, compare vacancies, and communicate their experience with families "
                "looking for support."
            ),
        },
        "how-it-works": {
            "title": "How Gobez works",
            "intro": "Three straightforward steps from tutor profile to first lesson.",
            "heading": "Register, apply, and get hired",
            "body": (
                "Create your profile with the subjects, grade levels, curricula, and areas you "
                "teach. "
                "Browse open vacancies, apply, and follow updates from your tutor dashboard."
            ),
        },
        "contact": {
            "title": "Contact Gobez",
            "intro": "We are here to help tutors understand the platform and their next step.",
            "heading": "Talk to the Gobez support team",
            "body": (
                "Email us at help@gobez.et and include the email address on your account so we can "
                "help you quickly."
            ),
        },
        "terms": {
            "title": "Terms of use",
            "intro": "The basic rules for using the Gobez tutoring job board.",
            "heading": "Use Gobez honestly and safely",
            "body": (
                "Keep your tutor profile accurate, only apply for vacancies you can fulfil, and "
                "communicate respectfully with families. Gobez may remove listings or accounts "
                "that are "
                "misleading, unsafe, or abusive."
            ),
        },
        "privacy": {
            "title": "Privacy",
            "intro": "How Gobez handles tutor information.",
            "heading": "Your information should stay purposeful and protected",
            "body": (
                "Gobez uses profile information to match tutors with relevant opportunities and to "
                "support applications. National ID documents are private and not displayed "
                "publicly. Before launch, these practices will be reviewed against Ethiopia's "
                "data-protection "
                "requirements."
            ),
        },
    }
    return render(request, "core/text_page.html", {"page": pages[page]})
