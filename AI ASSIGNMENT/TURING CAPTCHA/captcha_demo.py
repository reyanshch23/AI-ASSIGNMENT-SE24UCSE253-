"""
CAPTCHA Demo — Text-Based CAPTCHA Implementation
=================================================
Assignment 2 - Programming Assignment 1
Course: Artificial Intelligence

Demonstrates a simple text CAPTCHA system:
1. Generates a random challenge string
2. Displays it in distorted ASCII form
3. Validates user response
4. Checks response timing (too fast = potential bot)
5. Tracks attempts (too many failures = lockout)
"""

import random
import string
import time
import hashlib


# ─────────────────────────────────────────────
# CAPTCHA GENERATOR
# ─────────────────────────────────────────────

class TextCaptcha:
    """
    Simple ASCII text CAPTCHA generator.
    Generates a challenge string and validates responses.
    """

    CHAR_POOL = string.ascii_uppercase + string.digits
    # Exclude ambiguous characters: O, 0, I, 1, l
    CLEAN_POOL = ''.join(c for c in CHAR_POOL if c not in 'O0I1l')

    def __init__(self, length: int = 6, min_response_time: float = 1.0,
                 max_attempts: int = 3):
        self.length            = length
        self.min_response_time = min_response_time  # seconds
        self.max_attempts      = max_attempts
        self.attempts          = 0
        self._challenge        = None
        self._challenge_hash   = None
        self._start_time       = None

    def generate(self) -> str:
        """Generate a new CAPTCHA challenge."""
        self._challenge      = ''.join(random.choices(self.CLEAN_POOL, k=self.length))
        self._challenge_hash = hashlib.sha256(self._challenge.encode()).hexdigest()
        self._start_time     = time.time()
        return self._challenge

    def display(self):
        """Render the CAPTCHA in ASCII art style (simulates visual distortion)."""
        challenge = self._challenge
        print("\n  ┌" + "─" * (self.length * 4 + 2) + "┐")

        # Top noise line
        noise = ''.join(random.choices('░▒▓│┤╡╢╖╕╣║╗╝╜╛╠═╬╧╨╤╥╙╘╒╓╫╪┘┌', k=self.length * 4))
        print(f"  │ {noise[:self.length*3]} │")

        # Character line with spacing and visual "noise"
        char_line = '  '.join(f" {c} " for c in challenge)
        print(f"  │ {char_line} │")

        # Bottom noise line
        noise2 = ''.join(random.choices('·∙•◦▪▫■□▲△▼▽◆◇○●', k=self.length * 4))
        print(f"  │ {noise2[:self.length*3]} │")

        print("  └" + "─" * (self.length * 4 + 2) + "┘")
        print(f"  Type the {self.length} characters shown above (case-insensitive):")

    def validate(self, user_response: str) -> dict:
        """
        Validate user response.
        Checks:
          1. Correct answer
          2. Response time (not too fast = bot)
          3. Not too many attempts
        """
        if self._challenge is None:
            return {'valid': False, 'reason': 'No challenge generated'}

        if self.attempts >= self.max_attempts:
            return {'valid': False, 'reason': 'Too many attempts. Locked out.'}

        elapsed = time.time() - self._start_time
        self.attempts += 1

        # Timing check — humans need at least 1 second
        if elapsed < self.min_response_time:
            return {
                'valid': False,
                'reason': f'Response too fast ({elapsed:.2f}s). Possible bot!',
                'time': elapsed
            }

        # Answer check (case-insensitive)
        if user_response.strip().upper() == self._challenge.upper():
            return {
                'valid': True,
                'reason': 'CAPTCHA passed!',
                'time': elapsed,
                'attempts': self.attempts
            }
        else:
            remaining = self.max_attempts - self.attempts
            return {
                'valid': False,
                'reason': f'Incorrect answer. {remaining} attempt(s) remaining.',
                'time': elapsed
            }


# ─────────────────────────────────────────────
# MATH CAPTCHA
# ─────────────────────────────────────────────

class MathCaptcha:
    """Simple arithmetic CAPTCHA."""

    OPERATORS = ['+', '-', '×']

    def __init__(self):
        self._answer = None
        self._start_time = None

    def generate(self) -> str:
        op = random.choice(self.OPERATORS)
        if op == '+':
            a, b = random.randint(1, 20), random.randint(1, 20)
            self._answer = a + b
        elif op == '-':
            a, b = random.randint(5, 20), random.randint(1, 5)
            self._answer = a - b
        else:  # ×
            a, b = random.randint(2, 9), random.randint(2, 9)
            self._answer = a * b
        self._start_time = time.time()
        return f"What is {a} {op} {b}?"

    def validate(self, user_response: str) -> dict:
        elapsed = time.time() - self._start_time
        if elapsed < 0.5:
            return {'valid': False, 'reason': 'Response too fast — possible bot!'}
        try:
            if int(user_response.strip()) == self._answer:
                return {'valid': True, 'reason': 'Math CAPTCHA passed!'}
            return {'valid': False, 'reason': f'Wrong answer. Expected {self._answer}.'}
        except ValueError:
            return {'valid': False, 'reason': 'Invalid input — please enter a number.'}


# ─────────────────────────────────────────────
# HONEYPOT CAPTCHA
# ─────────────────────────────────────────────

def honeypot_check(form_data: dict) -> bool:
    """
    Honeypot technique:
    A hidden form field ('bot_trap') that humans never see or fill.
    If it's filled in, it's a bot.
    Returns True if human (field is empty), False if bot.
    """
    return form_data.get('bot_trap', '') == ''


# ─────────────────────────────────────────────
# DEMO
# ─────────────────────────────────────────────

def run_text_captcha_demo():
    print("\n" + "=" * 50)
    print("  TEXT CAPTCHA DEMO")
    print("=" * 50)

    captcha = TextCaptcha(length=6, min_response_time=0.5)
    challenge = captcha.generate()
    captcha.display()

    # Simulate user input (in real app, use input())
    # Uncomment below for interactive mode:
    # user_input = input("  Your answer: ")

    # For demo: simulate correct answer after realistic delay
    time.sleep(1.2)
    user_input = challenge  # Correct answer

    result = captcha.validate(user_input)
    status = "✅ PASS" if result['valid'] else "❌ FAIL"
    print(f"\n  Result  : {status}")
    print(f"  Message : {result['reason']}")
    print(f"  Time    : {result.get('time', 'N/A'):.2f}s")


def run_math_captcha_demo():
    print("\n" + "=" * 50)
    print("  MATH CAPTCHA DEMO")
    print("=" * 50)

    captcha = MathCaptcha()
    question = captcha.generate()
    print(f"\n  Question: {question}")

    # Simulate answering correctly
    time.sleep(0.8)
    result = captcha.validate(str(captcha._answer))
    status = "✅ PASS" if result['valid'] else "❌ FAIL"
    print(f"  Result  : {status} — {result['reason']}")


def run_honeypot_demo():
    print("\n" + "=" * 50)
    print("  HONEYPOT CAPTCHA DEMO")
    print("=" * 50)

    # Human submission (bot_trap field is empty)
    human_data = {'username': 'alice', 'bot_trap': ''}
    # Bot submission (bot fills all fields automatically)
    bot_data = {'username': 'bot123', 'bot_trap': 'filled by bot'}

    print(f"\n  Human form data : {human_data}")
    print(f"  Human passes    : {honeypot_check(human_data)}")
    print(f"\n  Bot form data   : {bot_data}")
    print(f"  Bot passes      : {honeypot_check(bot_data)}")


if __name__ == "__main__":
    run_text_captcha_demo()
    run_math_captcha_demo()
    run_honeypot_demo()

    print("\n" + "=" * 50)
    print("  ARCHITECTURE NOTE")
    print("=" * 50)
    print("""
  Full CAPTCHA system architecture:
  1. Client (Browser) requests page with CAPTCHA
  2. Server generates challenge + stores hash in session
  3. Client displays challenge to user
  4. User submits response
  5. Server validates:
       a. Response matches stored answer (hash comparison)
       b. Response time is human-realistic
       c. Honeypot field is empty
       d. Attempt count is within limit
  6. Server returns PASS/FAIL token
  """)
