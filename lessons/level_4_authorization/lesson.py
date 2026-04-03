"""Level 4 — Authorization & Roles.

Teaches: authentication vs authorization, roles, permissions,
and the principle of least privilege.

Analogy: Nightclub wristband colors grant different access areas.
"""

from utils.display import (
    banner, section_header, story_text, code_block, code_output,
    info, success, error, warning, wait_for_enter,
)


def run_lesson():
    """Run the Level 4 lesson on authorization and roles."""

    # ── Story ────────────────────────────────────────────────────────
    print()
    print(section_header("STORY: Inside the Club"))
    print()
    print(story_text(
        "You made it past the bouncer (authentication) and you're inside\n"
        "the club. But wait — the bouncer stamped a COLORED WRISTBAND on\n"
        "your wrist.\n\n"
        "  GREEN wristband  = Guest      -> dance floor only\n"
        "  GOLD  wristband  = VIP        -> dance floor + VIP lounge\n"
        "  RED   wristband  = Staff      -> everywhere (backstage too)\n\n"
        "The wristband doesn't prove WHO you are (that was the bouncer's\n"
        "job). It decides WHAT you're allowed to do inside."
    ))
    print()
    wait_for_enter()

    # ── Key Concept: Authentication vs Authorization ─────────────────
    print(section_header("KEY CONCEPT: Authentication vs Authorization"))
    print()
    print(info(
        "Authentication (AuthN) = WHO are you?\n"
        "  The bouncer checks your ID at the door.\n\n"
        "  Authorization  (AuthZ) = WHAT can you do?\n"
        "  Your wristband color controls which rooms you can enter."
    ))
    print()
    print(info(
        "Authentication always comes first. You can't get a wristband\n"
        "  without showing your ID. But once you're in, authorization\n"
        "  is what actually controls access."
    ))
    print()
    wait_for_enter()

    # ── Code Demo 1: Role-based permissions ──────────────────────────
    print(section_header("CODE DEMO: Roles & Permissions"))
    print()
    print(info("Let's model the nightclub with Python dictionaries."))
    print()
    print(code_block(
        '# Each role maps to a list of allowed areas\n'
        'PERMISSIONS = {\n'
        '    "guest": ["dance_floor"],\n'
        '    "vip":   ["dance_floor", "vip_lounge"],\n'
        '    "staff": ["dance_floor", "vip_lounge", "backstage"],\n'
        '}\n'
        '\n'
        '# Each user has a role (assigned after authentication)\n'
        'USERS = {\n'
        '    "alice": {"role": "guest"},\n'
        '    "bob":   {"role": "vip"},\n'
        '    "carol": {"role": "staff"},\n'
        '}\n'
        '\n'
        'def has_permission(username, area):\n'
        '    """Check if a user is allowed into a given area."""\n'
        '    user = USERS.get(username)\n'
        '    if user is None:\n'
        '        return False            # unknown person\n'
        '    role = user["role"]\n'
        '    allowed_areas = PERMISSIONS.get(role, [])\n'
        '    return area in allowed_areas'
    ))
    print()

    # Simulate the function and show output
    PERMISSIONS = {
        "guest": ["dance_floor"],
        "vip":   ["dance_floor", "vip_lounge"],
        "staff": ["dance_floor", "vip_lounge", "backstage"],
    }
    USERS = {
        "alice": {"role": "guest"},
        "bob":   {"role": "vip"},
        "carol": {"role": "staff"},
    }

    def has_permission(username, area):
        user = USERS.get(username)
        if user is None:
            return False
        role = user["role"]
        allowed_areas = PERMISSIONS.get(role, [])
        return area in allowed_areas

    print(code_output(f'has_permission("alice", "dance_floor")  -> {has_permission("alice", "dance_floor")}'))
    print(code_output(f'has_permission("alice", "vip_lounge")   -> {has_permission("alice", "vip_lounge")}'))
    print(code_output(f'has_permission("bob",   "vip_lounge")   -> {has_permission("bob", "vip_lounge")}'))
    print(code_output(f'has_permission("carol", "backstage")    -> {has_permission("carol", "backstage")}'))
    print(code_output(f'has_permission("eve",   "dance_floor")  -> {has_permission("eve", "dance_floor")}'))
    print()
    wait_for_enter()

    # ── Key Concept: Principle of Least Privilege ────────────────────
    print(section_header("KEY CONCEPT: Principle of Least Privilege"))
    print()
    print(info(
        "Give every user the MINIMUM access they need — nothing more.\n\n"
        "  Why? Because:\n"
        "  - If Alice's account is hacked, the attacker can only reach\n"
        "    the dance floor — not the VIP lounge or backstage.\n"
        "  - If Bob's account is hacked, the damage is limited to VIP\n"
        "    areas — the attacker still can't get backstage.\n\n"
        "  Real-world example: a 'viewer' on Google Docs can read but\n"
        "  not edit. They don't need edit access, so they don't get it."
    ))
    print()
    wait_for_enter()

    # ── Code Demo 2: Protected actions ───────────────────────────────
    print(section_header("CODE DEMO: Protecting Actions with Permission Checks"))
    print()
    print(info(
        "Every time someone tries to DO something, we check their role first."
    ))
    print()
    print(code_block(
        'def enter_area(username, area):\n'
        '    """Try to enter an area of the club."""\n'
        '    if has_permission(username, area):\n'
        '        print(f"{username} enters {area}. Welcome!")\n'
        '        return True\n'
        '    else:\n'
        '        print(f"{username} is NOT allowed in {area}. Denied!")\n'
        '        return False\n'
        '\n'
        'enter_area("alice", "dance_floor")\n'
        'enter_area("alice", "backstage")\n'
        'enter_area("carol", "backstage")'
    ))
    print()

    def enter_area(username, area):
        if has_permission(username, area):
            return f"{username} enters {area}. Welcome!"
        else:
            return f"{username} is NOT allowed in {area}. Denied!"

    print(code_output(enter_area("alice", "dance_floor")))
    print(code_output(enter_area("alice", "backstage")))
    print(code_output(enter_area("carol", "backstage")))
    print()
    wait_for_enter()

    # ── Summary ──────────────────────────────────────────────────────
    print(section_header("SUMMARY"))
    print()
    print(success("Authentication = WHO are you? (bouncer checks your ID)"))
    print(success("Authorization  = WHAT can you do? (wristband color)"))
    print(success("Roles group users by access level (guest, VIP, staff)"))
    print(success("Permissions map roles to allowed actions"))
    print(success("Principle of Least Privilege = minimum access needed"))
    print()
    print(info("Next up: an exercise where YOU build a role-based access system!"))
    print()
    wait_for_enter()
