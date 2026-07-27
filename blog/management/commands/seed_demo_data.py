from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone

from blog.models import Category, Tag, Post, AffiliateProduct
from core.models import SiteSettings, FAQ


CATEGORIES = [
    ("Home Improvement", "Upgrades and fixes for every room in the house."),
    ("Woodworking", "Beginner to advanced builds using hand and power tools."),
    ("DIY Decor", "Budget-friendly ways to personalize your space."),
    ("Furniture Builds", "Build your own furniture from raw materials."),
    ("Garden DIY", "Outdoor projects for yards, patios, and gardens."),
    ("Tools & Equipment", "Guides and reviews for the tools that make DIY possible."),
]

TAGS = ["weekend-project", "budget-friendly", "beginner-friendly", "power-tools",
        "upcycling", "small-space", "outdoor", "storage"]

POSTS = [
    {
        "title": "Build a Floating Wall Shelf in One Afternoon",
        "category": "Woodworking",
        "excerpt": "A clean, modern floating shelf you can build with basic tools and mount securely with hidden brackets.",
        "difficulty": "beginner",
        "estimated_cost": "$25–$40",
        "estimated_time": "2–3 hours",
        "materials": "1x8 pine board\nWood glue\nSanding sponge\nWood stain\nHidden shelf brackets",
        "tools_needed": "Circular saw\nDrill\nStud finder\nLevel",
        "safety_tips": "Wear eye protection when cutting.\nCheck for wiring/pipes before drilling into walls.",
        "content": (
            "Floating shelves are one of the highest-impact, lowest-effort upgrades you can make to any room. "
            "In this tutorial we'll build a solid pine floating shelf with a concealed bracket system so it looks "
            "like it's held up by magic.\n\n"
            "Start by cutting your board to length, then sand every surface starting at 120 grit and finishing at 220. "
            "Apply stain in thin, even coats, wiping off excess after five minutes. Once dry, locate your studs, "
            "mount the bracket, and slide the shelf into place. Check level before adding any weight."
        ),
        "is_featured": True,
    },
    {
        "title": "Turn a Wood Pallet Into a Rustic Coffee Table",
        "category": "Furniture Builds",
        "excerpt": "A step-by-step guide to safely disassembling a pallet and building a sturdy, industrial-style coffee table.",
        "difficulty": "intermediate",
        "estimated_cost": "$30–$60",
        "estimated_time": "1 weekend",
        "materials": "1 shipping pallet\n4 furniture casters\nWood screws\nPolyurethane finish",
        "tools_needed": "Pry bar\nCircular saw\nOrbital sander\nDrill",
        "safety_tips": "Only use heat-treated (HT stamped) pallets, never chemically treated ones.",
        "content": (
            "Pallet furniture gets a bad reputation for looking unfinished — this build fixes that with careful "
            "sanding and a proper finish coat.\n\n"
            "Begin by carefully prying apart the pallet boards using a flat bar, keeping the healthiest boards for "
            "the tabletop. Sand aggressively to remove any rough or splintered surfaces, then reassemble the "
            "frame with new screws for strength. Finish with two coats of polyurethane and attach locking casters."
        ),
        "is_featured": False,
    },
    {
        "title": "DIY Vertical Garden for Small Balconies",
        "category": "Garden DIY",
        "excerpt": "Grow herbs and small vegetables in almost no floor space using a simple vertical planter system.",
        "difficulty": "beginner",
        "estimated_cost": "$20–$35",
        "estimated_time": "1–2 hours",
        "materials": "Wooden pallet or slatted frame\nLandscape fabric\nPotting soil\nStaple gun",
        "tools_needed": "Staple gun\nScissors\nDrill",
        "safety_tips": "Secure the frame firmly to a wall or railing before planting — a loaded planter is heavy.",
        "content": (
            "If you're short on floor space, going vertical is the easiest way to fit a real garden onto a balcony.\n\n"
            "Line the back and sides of your frame with landscape fabric, stapling it tightly to create pockets. "
            "Fill each pocket with potting soil, then plant shallow-rooted herbs and greens near the top and "
            "heavier vegetables near the bottom for stability."
        ),
        "is_featured": False,
    },
    {
        "title": "Repaint Kitchen Cabinets Without Sanding",
        "category": "Home Improvement",
        "excerpt": "A bonding primer method that gives cabinets a factory-smooth finish without the mess of full sanding.",
        "difficulty": "intermediate",
        "estimated_cost": "$60–$120",
        "estimated_time": "1 weekend",
        "materials": "Bonding primer\nCabinet-grade paint\nDeglosser\nPainter's tape",
        "tools_needed": "Foam roller\nAngled brush\nScrewdriver",
        "safety_tips": "Work in a ventilated area and wear a respirator mask while priming and painting.",
        "content": (
            "Full cabinet sanding is messy and time-consuming — a bonding primer lets you skip most of it.\n\n"
            "Remove all doors and hardware, clean thoroughly with a deglosser, then apply one coat of bonding "
            "primer. Once dry, roll on two thin coats of cabinet-grade paint, sanding lightly with fine paper "
            "between coats for a smooth factory finish."
        ),
        "is_featured": False,
    },
]


class Command(BaseCommand):
    help = "Seed demo categories, tags, and posts so the site looks complete out of the box."

    def handle(self, *args, **options):
        SiteSettings.load()

        author, _ = User.objects.get_or_create(
            username="diyhub_editor",
            defaults={"email": "editor@diyhub.example", "first_name": "DIYHub", "last_name": "Editors"},
        )
        if not author.has_usable_password():
            author.set_password("changeme123")
            author.save()

        cat_objs = {}
        for name, desc in CATEGORIES:
            cat, _ = Category.objects.get_or_create(name=name, defaults={"description": desc})
            cat_objs[name] = cat

        tag_objs = [Tag.objects.get_or_create(name=t)[0] for t in TAGS]

        for data in POSTS:
            post, created = Post.objects.get_or_create(
                title=data["title"],
                defaults={
                    "author": author,
                    "category": cat_objs[data["category"]],
                    "excerpt": data["excerpt"],
                    "content": data["content"],
                    "difficulty": data["difficulty"],
                    "estimated_cost": data["estimated_cost"],
                    "estimated_time": data["estimated_time"],
                    "materials": data["materials"],
                    "tools_needed": data["tools_needed"],
                    "safety_tips": data["safety_tips"],
                    "status": "published",
                    "is_featured": data["is_featured"],
                    "published_at": timezone.now(),
                    "reading_time_minutes": 6,
                },
            )
            if created:
                post.tags.set(tag_objs[:3])

        if not FAQ.objects.exists():
            FAQ.objects.create(question="Are these projects beginner-friendly?",
                                answer="Most tutorials list a difficulty level and required tools up front, so you can pick projects that match your experience.",
                                order=1)
            FAQ.objects.create(question="Can I submit my own DIY project?",
                                answer="Yes — reach out through the contact form and we'll follow up about guest tutorials.",
                                order=2)

        self.stdout.write(self.style.SUCCESS("Demo data seeded successfully."))
