import streamlit as st
import random
import time
import os
import pickle
import re

from dotenv import load_dotenv
from google import genai


# Configure HTTP client
os.environ.setdefault("GOOGLE_GENAI_HTTP_CLIENT", "httpx")


# Load environment variables
load_dotenv()

# Get Gemini API Key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        api_key = None

if not api_key:
    raise ValueError(
        "Gemini API key is missing. Please configure "
        "GEMINI_API_KEY in Streamlit Cloud Secrets."
    )

# Initialize Gemini AI
client = genai.Client(api_key=api_key)


# Load trained ML pipeline
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "marketing_model.pkl"
)

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"ML model file not found: {MODEL_PATH}"
    )

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)



# Clean text
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


# Platform-specific marketing strategy
def get_platform_strategy(platform):

    strategies = {
        "Instagram": """
        - Write an engaging and visually appealing caption.
        - Use a strong first line to capture attention.
        - Keep paragraphs short and easy to read.
        - Use a friendly and conversational tone.
        - Make the content suitable for Instagram users.
        """,

        "Facebook": """
        - Use a conversational and relatable writing style.
        - Explain the service in a clear and helpful way.
        - Focus on audience problems and practical solutions.
        - Encourage meaningful comments, inquiries or engagement.
        """,

        "LinkedIn": """
        - Use a professional and informative writing style.
        - Focus on business challenges and professional value.
        - Build credibility through useful information.
        - Avoid excessive emojis and overly promotional language.
        """,

        "TikTok": """
        - Start with a short and attention-grabbing hook.
        - Use simple, conversational language.
        - Make the message suitable for short-form video content.
        - Create curiosity and encourage viewers to take action.
        """
    }

    return strategies.get(
        platform,
        "Use clear, professional and audience-focused marketing content."
    )


# Service-specific marketing strategy
def get_service_strategy(service):

    service_name = service.lower()

    service_strategies = {
        "seo": """
        Focus on search visibility, relevant website traffic,
        keyword relevance, website optimization and long-term
        organic growth. Do not promise guaranteed rankings.
        """,

        "shopify": """
        Focus on professional Shopify store development,
        user-friendly shopping experiences, store functionality,
        mobile responsiveness and e-commerce usability.
        """,

        "website": """
        Focus on professional website development,
        responsive design, user experience, website functionality,
        business credibility and easy navigation.
        """,

        "social media": """
        Focus on social media presence, audience engagement,
        consistent branding, content strategy and meaningful
        communication with potential customers.
        """,

        "graphic": """
        Focus on visual identity, professional designs,
        brand consistency, creative communication and
        attractive marketing visuals.
        """,

        "video editing": """
        Focus on engaging video storytelling, smooth editing,
        audience retention, visual quality and content
        suitable for social media platforms.
        """,

        "content writing": """
        Focus on clear communication, valuable information,
        audience relevance, brand voice and engaging written content.
        """,

        "amazon": """
        Focus on Amazon seller support, listing optimization,
        product presentation, marketplace visibility and
        professional e-commerce management.
        """,

        "digital marketing": """
        Focus on online brand visibility, digital campaigns,
        audience targeting, marketing strategy and measurable
        business objectives.
        """
    }

    for keyword, strategy in service_strategies.items():
        if keyword in service_name:
            return strategy

    return f"""
    Focus on the actual value, practical applications and
    business benefits of {service}. Explain how this service
    addresses relevant audience needs without making unsupported claims.
    """


# Content Quality Checker
def check_content_quality(generated_content):

    print("\n")
    print("=" * 50)
    print("       VERSORA AI - CONTENT QUALITY CHECK")
    print("=" * 50)

    variations = re.split(
        r"VARIATION\s*[123]\s*[-:–]",
        generated_content,
        flags=re.IGNORECASE
    )

    variations = variations[1:]

    print("\nChecking generated content...\n")

    if len(variations) == 3:
        print("[PASS] Three content variations generated.")
    else:
        print("[WARNING] Expected 3 variations, found:", len(variations))

    hooks = []

    for index, variation in enumerate(variations, start=1):

        print(f"\nVariation {index}:")

        hook_match = re.search(
            r"HOOK\s*:\s*(.*?)(?=\n\s*MAIN CONTENT\s*:)",
            variation,
            re.IGNORECASE | re.DOTALL
        )

        if hook_match and hook_match.group(1).strip():

            hook = hook_match.group(1).strip()
            hooks.append(hook.lower())

            print("[PASS] Hook is available.")

        else:
            print("[WARNING] Hook is missing or empty.")

        main_match = re.search(
            r"MAIN CONTENT\s*:\s*(.*?)(?=\n\s*KEY BENEFITS\s*:)",
            variation,
            re.IGNORECASE | re.DOTALL
        )

        if main_match and main_match.group(1).strip():
            print("[PASS] Main content is available.")
        else:
            print("[WARNING] Main content is missing or empty.")

        benefits_match = re.search(
            r"KEY BENEFITS\s*:\s*(.*?)(?=\n\s*CALL TO ACTION\s*:)",
            variation,
            re.IGNORECASE | re.DOTALL
        )

        if benefits_match:

            benefits = [
                line.strip()
                for line in benefits_match.group(1).splitlines()
                if re.match(r"^\s*(?:[-*•]|\d+[.)])\s+", line)
            ]

            if len(benefits) == 3:
                print("[PASS] Exactly 3 benefits available.")
            else:
                print(
                    f"[WARNING] Expected 3 benefits, found: {len(benefits)}"
                )

        else:
            print("[WARNING] Key benefits are missing.")

        cta_match = re.search(
            r"CALL TO ACTION\s*:\s*(.*?)(?=\n\s*HASHTAGS\s*:)",
            variation,
            re.IGNORECASE | re.DOTALL
        )

        if cta_match and cta_match.group(1).strip():
            print("[PASS] Call to Action is available.")
        else:
            print("[WARNING] Call to Action is missing or empty.")

        hashtags_match = re.search(
            r"HASHTAGS\s*:\s*(.*)",
            variation,
            re.IGNORECASE | re.DOTALL
        )

        if hashtags_match:

            hashtags = re.findall(
                r"(?<!\w)#[A-Za-z0-9_]+",
                hashtags_match.group(1)
            )

            if len(hashtags) == 5:
                print("[PASS] Exactly 5 hashtags available.")
            else:
                print(
                    f"[WARNING] Expected 5 hashtags, found: {len(hashtags)}"
                )

        else:
            print("[WARNING] Hashtags section is missing.")

    if len(hooks) != len(set(hooks)):
        print("\n[WARNING] Duplicate hooks detected.")
    elif hooks:
        print("\n[PASS] No duplicate hooks detected.")

    print("\n" + "=" * 50)
    print("       QUALITY CHECK COMPLETED")
    print("=" * 50)


# Generate all three marketing content variations
def generate_content(
    business,
    service,
    audience,
    objective,
    platform,
    previous_content=None
):

    # Step 1: Predict marketing category using ML
    request = f"{objective} {service} for {audience}"
    cleaned_text = clean_text(request)
    category = model.predict([cleaned_text])[0]

    # Step 2: Select creative direction
    creative_directions = [
        "Start with a surprising business insight.",
        "Focus on a common problem faced by the target audience.",
        "Use a curiosity-driven opening question.",
        "Highlight missed business opportunities.",
        "Use a relatable real-world business situation.",
        "Highlight an overlooked benefit of the service.",
        "Use a bold and thought-provoking hook.",
        "Focus on business growth and performance.",
        "Challenge a common misconception about the service.",
        "Use a short storytelling approach."
    ]

    creative_direction = random.choice(creative_directions)

    # Step 3: Get platform and service strategies
    platform_strategy = get_platform_strategy(platform)
    service_strategy = get_service_strategy(service)

    # Step 4: Create Gemini prompt
    prompt = f"""
You are an expert digital marketing content strategist
working for a professional digital agency.

Your task is to generate THREE high-quality, unique
and practical marketing content variations.

BUSINESS INFORMATION:

Business Name: {business}
Digital Service: {service}
Target Audience: {audience}
Marketing Objective: {objective}
Social Media Platform: {platform}
ML Predicted Marketing Category: {category}

SERVICE-SPECIFIC STRATEGY:

{service_strategy}

PLATFORM-SPECIFIC STRATEGY:

{platform_strategy}

CREATIVE DIRECTION:

{creative_direction}

PREVIOUS CONTENT TO AVOID REPEATING:

{previous_content if previous_content else "No previous content available."}

IMPORTANT CONTENT RULES:

1. Focus only on the selected digital agency service.
2. Address the actual needs and problems of the target audience.
3. Explain how the selected service provides value.
4. Use natural, human-like and professional language.
5. Avoid generic marketing phrases and unnecessary repetition.
6. Do not invent statistics, prices, discounts or achievements.
7. Do not promise guaranteed results.
8. Do not generate physical product-selling content.
9. Adapt the writing style to the selected platform.
10. Do not copy previous hooks, sentences or CTAs.
11. Make all three variations different in their ideas and approaches.
12. Follow the selected marketing objective.
13. Mention the business name naturally where appropriate.
14. Avoid keyword stuffing and excessive emojis.

GENERATE EXACTLY THREE VARIATIONS:

VARIATION 1 - PROFESSIONAL:

Use an informative and professional approach.
Focus on service value, expertise and business credibility.
Explain the practical value of the service.

VARIATION 2 - CREATIVE:

Use an unexpected, curiosity-driven or storytelling approach.
Create an interesting hook.
Make the content memorable and engaging.

VARIATION 3 - PERSUASIVE:

Focus on a real audience problem or business challenge.
Explain how the service can help address it.
Encourage the audience to take the next step.

EACH VARIATION MUST INCLUDE:

HOOK:
Write one strong and unique opening line.

MAIN CONTENT:
Write one meaningful paragraph.
Explain the service and its relevance to the target audience.

KEY BENEFITS:
Provide exactly 3 specific and relevant benefits.
Do not repeat the same benefit unnecessarily.

CALL TO ACTION:
Write one clear, natural and action-oriented closing line.

HASHTAGS:
Provide exactly 5 relevant hashtags.

Return all three variations with clear headings.
Do not include introductory explanations or extra commentary.
"""

    # Step 5: Generate content using Gemini
    generated_content = None

    for attempt in range(3):

        try:
            print(
                f"Generating content... Attempt {attempt + 1}/3"
            )

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config={
                    "temperature": 1.0,
                    "top_p": 0.95
                }
            )

            generated_content = response.text

            if generated_content:
                print("Content generated successfully!")
                break

        except Exception as e:

            print(f"Attempt {attempt + 1} failed: {e}")

            if attempt < 2:
                time.sleep(2 ** (attempt + 1))
            else:
                raise Exception(
                    f"Gemini AI generation failed: {e}"
                )

    if not generated_content:
        raise Exception("Gemini returned an empty response.")

    # Step 6: Prepare final marketing content
    content = f"""
==================================================
          VERSORA AI - MARKETING CONTENT
==================================================

Business: {business}
Service: {service}
Target Audience: {audience}
Marketing Objective: {objective}
Social Media Platform: {platform}
Predicted Marketing Category: {category}

==================================================
             THREE CONTENT VARIATIONS
==================================================

{generated_content}

==================================================
"""

    return category, content


# Generate one selected variation
def generate_single_variation(
    business,
    service,
    audience,
    objective,
    platform,
    category,
    variation_number,
    previous_content=None
):

    styles = {
        1: "PROFESSIONAL",
        2: "CREATIVE",
        3: "PERSUASIVE"
    }

    if variation_number not in styles:
        raise ValueError("Invalid variation number.")

    selected_style = styles[variation_number]

    platform_strategy = get_platform_strategy(platform)
    service_strategy = get_service_strategy(service)

    prompt = f"""
You are a professional digital marketing content strategist.

Generate ONE completely new marketing content variation.

BUSINESS INFORMATION:

Business Name: {business}
Digital Service: {service}
Target Audience: {audience}
Marketing Objective: {objective}
Social Media Platform: {platform}
ML Predicted Category: {category}

SERVICE STRATEGY:

{service_strategy}

PLATFORM STRATEGY:

{platform_strategy}

SELECTED WRITING STYLE:

{selected_style}

PREVIOUS CONTENT TO AVOID REPEATING:

{previous_content if previous_content else "No previous content available."}

INSTRUCTIONS:

1. Generate completely fresh content.
2. Do not copy previous hooks, sentences or CTAs.
3. Focus on the selected digital service.
4. Address the target audience's actual needs.
5. Follow the marketing objective.
6. Adapt content to the selected social media platform.
7. Use natural and professional language.
8. Do not invent prices, discounts, statistics or achievements.
9. Do not promise guaranteed results.
10. Do not generate physical product-selling content.
11. Use a different marketing approach from previous content.

For PROFESSIONAL style:
Focus on expertise, useful information and credibility.

For CREATIVE style:
Focus on curiosity, storytelling and unexpected ideas.

For PERSUASIVE style:
Focus on audience problems, service value and action.

INCLUDE EXACTLY THESE SECTIONS:

HOOK:
One attention-grabbing opening line.

MAIN CONTENT:
One meaningful paragraph promoting the selected service.

KEY BENEFITS:
Exactly 3 relevant benefits.

CALL TO ACTION:
One action-oriented closing line.

HASHTAGS:
Exactly 5 relevant hashtags.

Return only the requested sections.
"""

    generated_content = None

    for attempt in range(3):

        try:
            print(
                f"\nRegenerating {selected_style} variation... "
                f"Attempt {attempt + 1}/3"
            )

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config={
                    "temperature": 1.0,
                    "top_p": 0.95
                }
            )

            generated_content = response.text

            if generated_content:
                print("\nNew variation generated successfully!")
                break

        except Exception as e:

            print(f"\nAttempt {attempt + 1} failed: {e}")

            if attempt < 2:
                time.sleep(2 ** (attempt + 1))
            else:
                raise Exception(
                    "Gemini AI is temporarily unavailable. "
                    "Please try again later."
                )

    if not generated_content:
        raise Exception("Gemini returned an empty response.")

    return (
        f"VARIATION {variation_number} - {selected_style}:\n\n"
        f"{generated_content.strip()}\n"
    )


# Replace one selected variation in existing content
def replace_variation(content, new_variation, variation_number):

    pattern = (
        rf"(?ms)^VARIATION\s*{variation_number}\s*[-:–].*?"
        rf"(?=^VARIATION\s*[123]\s*[-:–]|\n={{5,}}|\Z)"
    )

    updated_content, replacements = re.subn(
        pattern,
        new_variation.strip() + "\n\n",
        content,
        count=1,
        flags=re.IGNORECASE
    )

    if replacements == 0:
        raise Exception(
            "Could not find the selected variation in existing content."
        )

    return updated_content


# Save generated content to a text file
def save_content(content):

    os.makedirs("generated_content", exist_ok=True)

    filename = time.strftime(
        "marketing_content_%Y%m%d_%H%M%S"
    ) + f"_{int(time.time() * 1000) % 1000}.txt"

    filepath = os.path.join(
        "generated_content",
        filename
    )

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(content)

    print("\nContent saved successfully!")
    print("File Location:", filepath)


# Main Program
if __name__ == "__main__":

    print("\n==========================================")
    print("       WELCOME TO VERSORA AI")
    print("       MARKETING CONTENT GENERATOR")
    print("==========================================")

    business = input("\nEnter your business name: ").strip()
    service = input("Enter your digital service: ").strip()
    audience = input("Enter your target audience: ").strip()
    objective = input("Enter your marketing objective: ").strip()

    if not business or not service or not audience or not objective:

        print("\nError: All fields are required!")

    else:

        print("\nSelect Social Media Platform:")
        print("1. Instagram")
        print("2. Facebook")
        print("3. LinkedIn")
        print("4. TikTok")

        platform_choice = input("\nEnter your choice (1-4): ").strip()

        platforms = {
            "1": "Instagram",
            "2": "Facebook",
            "3": "LinkedIn",
            "4": "TikTok"
        }

        if platform_choice not in platforms:

            print("\nInvalid platform selection!")

        else:

            platform = platforms[platform_choice]

            print("\nSelected Platform:", platform)

            try:

                category, content = generate_content(
                    business,
                    service,
                    audience,
                    objective,
                    platform
                )

                while True:

                    print("\nPredicted Marketing Category:", category)
                    print(content)

                    check_content_quality(content)

                    print("\n==========================================")
                    print("       CONTENT CUSTOMIZATION MENU")
                    print("==========================================")

                    print("1. Save Current Content")
                    print("2. Regenerate All 3 Variations")
                    print("3. Regenerate a Specific Variation")
                    print("4. Exit Without Saving")

                    choice = input("\nEnter your choice (1-4): ").strip()

                    if choice == "1":

                        save_content(content)
                        break

                    elif choice == "2":

                        print("\nRegenerating all variations...")

                        category, content = generate_content(
                            business,
                            service,
                            audience,
                            objective,
                            platform,
                            previous_content=content
                        )

                    elif choice == "3":

                        print("\nSelect Variation to Regenerate:")
                        print("1. Professional")
                        print("2. Creative")
                        print("3. Persuasive")

                        variation_choice = input(
                            "\nEnter your choice (1-3): "
                        ).strip()

                        if variation_choice not in ["1", "2", "3"]:
                            print("\nInvalid variation selection!")
                            continue

                        variation_number = int(variation_choice)

                        new_variation = generate_single_variation(
                            business,
                            service,
                            audience,
                            objective,
                            platform,
                            category,
                            variation_number,
                            previous_content=content
                        )

                        content = replace_variation(
                            content,
                            new_variation,
                            variation_number
                        )

                        print("\nSelected variation updated successfully!")

                    elif choice == "4":

                        print("\nContent was not saved.")
                        break

                    else:

                        print("\nInvalid choice! Please select 1-4.")

            except Exception as e:

                print("\nError generating marketing content:", e)
                print("Please check your connection and try again.")

    print("\nThank you for using VERSORA AI!")