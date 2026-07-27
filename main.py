import os
from datetime import datetime

# ---------------------------------------------------------
# File names used to store data permanently
# ---------------------------------------------------------
POSTS_FILE = "posts.txt"
PLATFORMS_FILE = "platforms.txt"
ENGAGEMENT_FILE = "engagement.txt"


# ---------------------------------------------------------
# Quality-of-life helper
# ---------------------------------------------------------
def clear_screen():
    """Clears the console screen to keep the menu clean."""
    os.system('cls' if os.name == 'nt' else 'clear')


# ---------------------------------------------------------
# Setup functions
# ---------------------------------------------------------
def setup_platforms_file():
    """Creates platforms.txt with some starting data if it does not exist yet."""
    if os.path.exists(PLATFORMS_FILE) == False:
        file = open(PLATFORMS_FILE, "w")
        file.write("PL01|Instagram|10500\n")
        file.write("PL02|TikTok|25000\n")
        file.write("PL03|X|8000\n")
        file.write("PL04|LinkedIn|3200\n")
        file.close()


def read_platforms():
    """Reads platforms.txt and returns the data as a dictionary.
    The key is the platform name (lowercase) and the value is the follower count."""
    platforms = {}
    if os.path.exists(PLATFORMS_FILE):
        file = open(PLATFORMS_FILE, "r")
        for line in file:
            line = line.strip()
            if line != "":
                parts = line.split("|")
                name = parts[1]
                followers = int(parts[2])
                platforms[name.lower()] = followers
        file.close()
    return platforms


def get_valid_platform(prompt):
    """Keeps asking until the user enters a non-empty platform name.
    Any platform name is accepted (not limited to a fixed list), so users
    can add posts for platforms not yet listed in platforms.txt."""
    while True:
        text = input(prompt).strip()

        if text == "":
            print("Platform cannot be empty.")
            continue

        return text


# ---------------------------------------------------------
# Post file reading / writing
# ---------------------------------------------------------
def read_posts():
    """Reads posts.txt and returns a list where each post is a dictionary."""
    posts = []
    if os.path.exists(POSTS_FILE):
        file = open(POSTS_FILE, "r")
        for line in file:
            line = line.strip()
            if line != "":
                parts = line.split("|")
                post = {
                    "id": parts[0],
                    "platform": parts[1],
                    "caption": parts[2],
                    "date": parts[3],
                    "status": parts[4],
                }
                posts.append(post)
        file.close()
    return posts


def write_posts(posts):
    """Rewrites posts.txt using the current list of posts."""
    file = open(POSTS_FILE, "w")
    for post in posts:
        line = post["id"] + "|" + post["platform"] + "|" + post["caption"] + "|" + post["date"] + "|" + post["status"] + "\n"
        file.write(line)
    file.close()


# ---------------------------------------------------------
# Input validation helper functions
# ---------------------------------------------------------
def get_whole_number(prompt):
    """Keeps asking the user for input until a valid non-negative whole number is given."""
    while True:
        text = input(prompt)
        try:
            number = int(text)
        except ValueError:
            print("Please enter a whole number (no letters or symbols).")
            continue
        if number < 0:
            print("Please enter a number that is 0 or more.")
            continue
        return number


def get_valid_date(prompt):
    """Keeps asking until the user enters a date in DD/MM/YYYY format."""
    while True:
        text = input(prompt)
        try:
            datetime.strptime(text, "%d/%m/%Y")
            return text
        except ValueError:
            print("That date is not valid. Please use the format DD/MM/YYYY.")


# ---------------------------------------------------------
# Menu option 1: Add a new post
# ---------------------------------------------------------
def add_post():
    clear_screen()
    print("\n--- Add New Post ---")
    print("(Press Enter with no Post ID to cancel and return to the menu)")
    posts = read_posts()

    # check that the ID does not already exist
    while True:
        post_id = input("Enter Post ID: ").strip()

        if post_id == "":
            print("Cancelled. No post was added.")
            input("Press Enter to return to the menu...")
            return

        id_found = False
        for post in posts:
            if post["id"] == post_id:
                id_found = True
        if id_found == True:
            print("That Post ID already exists. Please use a different one.")
        else:
            break

    platform = get_valid_platform("Enter Platform (e.g. Instagram, TikTok, X): ")
    caption = input("Enter Caption (optional - press Enter to leave blank): ").strip()
    date_text = get_valid_date("Enter Scheduled Date (DD/MM/YYYY): ")

    file = open(POSTS_FILE, "a")
    file.write(post_id + "|" + platform + "|" + caption + "|" + date_text + "|Draft\n")
    file.close()

    print("Post added successfully! Status is set to Draft.")
    input("Press Enter to return to the menu...")


# ---------------------------------------------------------
# Menu option 2: Update post status
# ---------------------------------------------------------
def update_status():
    clear_screen()
    print("\n--- Update Post Status ---")
    print("(Press Enter with no Post ID to cancel and return to the menu)")
    posts = read_posts()

    if len(posts) == 0:
        print("There are no posts yet.")
        input("Press Enter to return to the menu...")
        return

    for post in posts:
        print(post["id"] + " - Current status: " + post["status"])

    post_id = input("\nEnter the Post ID to update: ").strip()

    if post_id == "":
        print("Cancelled. No changes were made.")
        input("Press Enter to return to the menu...")
        return

    post_found = False
    for post in posts:
        if post["id"] == post_id:
            post_found = True
            print("Current status: " + post["status"])
            print("1. Change to Scheduled")
            print("2. Change to Posted")
            print("(Press Enter with no choice to cancel)")
            choice = input("Enter your choice (1 or 2): ").strip()

            if choice == "":
                print("Cancelled. No changes were made.")
                input("Press Enter to return to the menu...")
                return
            elif choice == "1":
                post["status"] = "Scheduled"
            elif choice == "2":
                post["status"] = "Posted"
            else:
                print("Invalid choice. Status was not changed.")
                input("Press Enter to return to the menu...")
                return

    if post_found == False:
        print("No post found with that ID.")
    else:
        write_posts(posts)
        print("Status updated successfully.")

    input("Press Enter to return to the menu...")


# ---------------------------------------------------------
# Menu option 3: Record engagement metrics
# ---------------------------------------------------------
def record_engagement():
    clear_screen()
    print("\n--- Record Engagement ---")
    print("(Press Enter with no Post ID to cancel and return to the menu)")
    post_id = input("Enter the Post ID: ").strip()

    if post_id == "":
        print("Cancelled. No engagement was recorded.")
        input("Press Enter to return to the menu...")
        return

    posts = read_posts()

    matching_post = None
    for post in posts:
        if post["id"] == post_id:
            matching_post = post

    if matching_post == None:
        print("No post found with that ID.")
    elif matching_post["status"] != "Posted":
        print("This post is still '" + matching_post["status"] + "'.")
        print("You can only record engagement for posts that are Posted.")
    else:
        likes = get_whole_number("Likes: ")
        comments = get_whole_number("Comments: ")
        shares = get_whole_number("Shares: ")
        views = get_whole_number("Views: ")

        file = open(ENGAGEMENT_FILE, "a")
        file.write(post_id + "|" + str(likes) + "|" + str(comments) + "|" + str(shares) + "|" + str(views) + "\n")
        file.close()

        print("Engagement recorded successfully.")

    input("Press Enter to return to the menu...")


# ---------------------------------------------------------
# Menu option 4: Display content calendar (sorted by date)
# ---------------------------------------------------------
def sort_posts_by_date(posts):
    """Sorts the list of posts by scheduled date using a simple bubble sort
    (this uses nested loops, as covered in class)."""
    number_of_posts = len(posts)

    for i in range(number_of_posts):
        for j in range(0, number_of_posts - i - 1):
            date_1 = datetime.strptime(posts[j]["date"], "%d/%m/%Y")
            date_2 = datetime.strptime(posts[j + 1]["date"], "%d/%m/%Y")
            if date_1 > date_2:
                # swap the two posts
                temp = posts[j]
                posts[j] = posts[j + 1]
                posts[j + 1] = temp

    return posts


def display_calendar():
    clear_screen()
    print("\n--- Content Calendar ---")
    posts = read_posts()
    posts = sort_posts_by_date(posts)

    print("-" * 55)
    print("ID".ljust(10) + "DATE".ljust(13) + "PLATFORM".ljust(14) + "STATUS")
    print("-" * 55)

    if len(posts) == 0:
        print("No posts have been added yet.")
    else:
        for post in posts:
            caption_preview = post["caption"]
            if caption_preview == "":
                caption_preview = "(no caption)"
            elif len(caption_preview) > 20:
                caption_preview = caption_preview[0:20] + "..."
            print(post["id"].ljust(10) + post["date"].ljust(13) + post["platform"].ljust(14) + post["status"])
            print("   Caption: " + caption_preview)

    print("-" * 55)
    input("Press Enter to return to the menu...")


# ---------------------------------------------------------
# Menu option 5 & 6: Generate / export performance report
# ---------------------------------------------------------
def generate_report(export=False):
    clear_screen()
    print("\n--- Performance Report ---")
    posts = read_posts()
    platforms = read_platforms()

    report_lines = []
    report_lines.append("=====================================")
    report_lines.append("PERFORMANCE REPORT")
    report_lines.append("=====================================")

    if len(posts) == 0:
        report_lines.append("No posts available to report on.")
    else:
        # Read engagement data into a dictionary: post_id -> total engagement
        engagement_totals = {}
        if os.path.exists(ENGAGEMENT_FILE):
            file = open(ENGAGEMENT_FILE, "r")
            for line in file:
                line = line.strip()
                if line != "":
                    parts = line.split("|")
                    post_id = parts[0]
                    likes = int(parts[1])
                    comments = int(parts[2])
                    shares = int(parts[3])
                    views = int(parts[4])
                    total = likes + comments + shares + views
                    engagement_totals[post_id] = total
            file.close()

        # Count posts per platform
        posts_per_platform = {}
        engagement_per_platform = {}
        for post in posts:
            platform_name = post["platform"]
            if platform_name in posts_per_platform:
                posts_per_platform[platform_name] = posts_per_platform[platform_name] + 1
            else:
                posts_per_platform[platform_name] = 1

            if post["id"] in engagement_totals:
                add_amount = engagement_totals[post["id"]]
                if platform_name in engagement_per_platform:
                    engagement_per_platform[platform_name] = engagement_per_platform[platform_name] + add_amount
                else:
                    engagement_per_platform[platform_name] = add_amount

        report_lines.append("\nTotal Posts per Platform:")
        for platform_name in posts_per_platform:
            count = posts_per_platform[platform_name]
            report_lines.append("  " + platform_name + ": " + str(count) + " post(s)")

        # Find the best performing post using a simple loop (no advanced max() with key)
        report_lines.append("\nBest Performing Post:")
        best_post_id = None
        best_total = -1
        for post_id in engagement_totals:
            if engagement_totals[post_id] > best_total:
                best_total = engagement_totals[post_id]
                best_post_id = post_id

        if best_post_id == None:
            report_lines.append("  No engagement has been recorded yet.")
        else:
            best_platform = ""
            for post in posts:
                if post["id"] == best_post_id:
                    best_platform = post["platform"]

            report_lines.append("  Post ID: " + best_post_id)
            report_lines.append("  Platform: " + best_platform)
            report_lines.append("  Total Engagement: " + str(best_total))

            if best_platform.lower() in platforms:
                followers = platforms[best_platform.lower()]
                if followers > 0:
                    rate = (best_total / followers) * 100
                    report_lines.append("  Engagement Rate: " + format(rate, ".2f") + "% (based on " + str(followers) + " followers)")

        # Find platform with the most total interaction
        report_lines.append("\nMost Interactive Platform:")
        top_platform = None
        top_total = -1
        for platform_name in engagement_per_platform:
            if engagement_per_platform[platform_name] > top_total:
                top_total = engagement_per_platform[platform_name]
                top_platform = platform_name

        if top_platform == None:
            report_lines.append("  No engagement has been recorded yet.")
        else:
            report_lines.append("  " + top_platform)

    full_report = "\n".join(report_lines)

    if export == True:
        file = open("report.txt", "w")
        file.write(full_report + "\n")
        file.close()
        print("Report has been saved to report.txt")
    else:
        print(full_report)

    input("Press Enter to return to the menu...")


# ---------------------------------------------------------
# Main program loop
# ---------------------------------------------------------
def main():
    setup_platforms_file()

    running = True
    while running == True:
        clear_screen()
        print("\n=====================================")
        print("     SOCIAL MEDIA CONTENT PLANNER")
        print("=====================================")
        print("1. Add New Post")
        print("2. Update Post Status")
        print("3. Record Engagement Metrics")
        print("4. Display Content Calendar")
        print("5. Generate Performance Report")
        print("6. Export Performance Report")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_post()
        elif choice == "2":
            update_status()
        elif choice == "3":
            record_engagement()
        elif choice == "4":
            display_calendar()
        elif choice == "5":
            generate_report(export=False)
        elif choice == "6":
            generate_report(export=True)
        elif choice == "7":
            print("Goodbye! Thanks for using the Social Media Content Planner.")
            running = False
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


# Start the program
if __name__ == "__main__":
    main()