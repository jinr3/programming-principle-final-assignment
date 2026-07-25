import os
from datetime import datetime

# ==========================================
# FILE CONSTANTS
# ==========================================
POSTS_FILE = "posts.txt"
ENGAGEMENT_FILE = "engagement.txt"
PLATFORMS_FILE = "platforms.txt"

# ==========================================
# HELPER FUNCTIONS (Modularity & UX)
# ==========================================
def clear_screen():
    """Clears the console screen to keep the menu clean."""
    os.system('cls' if os.name == 'nt' else 'clear')

def get_valid_integer(prompt):
    """Continuously prompts the user until a valid integer is entered."""
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Error: Value cannot be negative. Please try again.")
                continue
            return value
        except ValueError:
            print("Error: Invalid input. Please enter a whole number.")

def initialize_platforms():
    """Creates platforms.txt with default data if it does not exist."""
    if not os.path.exists(PLATFORMS_FILE):
        with open(PLATFORMS_FILE, "w") as f:
            # Platform ID | Platform Name | Follower Count
            f.write("PL01|Instagram|10500\n")
            f.write("PL02|TikTok|25000\n")
            f.write("PL03|X|8000\n")
            f.write("PL04|LinkedIn|3200\n")

def load_platforms():
    """Reads platforms.txt and returns a dictionary of platforms and their follower counts."""
    platforms = {}
    if os.path.exists(PLATFORMS_FILE):
        with open(PLATFORMS_FILE, "r") as f:
            for line in f:
                if line.strip():
                    pid, name, followers = line.strip().split('|')
                    platforms[name.lower()] = int(followers)
    return platforms

# ==========================================
# CORE DATA FUNCTIONS (File Handling)
# ==========================================
def load_posts():
    """Reads posts.txt and returns a list of post dictionaries."""
    posts = []
    if os.path.exists(POSTS_FILE):
        with open(POSTS_FILE, "r") as f:
            for line in f:
                if line.strip():
                    pid, plat, cap, date, status = line.strip().split('|')
                    posts.append({'id': pid, 'plat': plat, 'cap': cap, 'date': date, 'status': status})
    return posts

def save_posts(posts):
    """Writes the updated list of dictionaries back to posts.txt."""
    with open(POSTS_FILE, "w") as f:
        for p in posts:
            f.write(f"{p['id']}|{p['plat']}|{p['cap']}|{p['date']}|{p['status']}\n")

# ==========================================
# MENU OPTION FUNCTIONS (System Features)
# ==========================================
def add_post():
    """Option 1: Prompts user to add a new post with ID and Date validation."""
    clear_screen()
    print("\nOption 1: Add New Post")
    
    posts = load_posts()
    existing_ids = [p['id'] for p in posts]
    
    # 1. Validate Post ID uniqueness
    while True:
        pid = input("Enter Post ID: ").strip()
        if pid in existing_ids:
            print("Error: Post ID already exists. Please enter a unique ID.")
        elif not pid:
            print("Error: Post ID cannot be empty.")
        else:
            break
            
    plat = input("Enter Platform: ").strip()
    cap = input("Enter Caption: ").strip()
    
    # 2. Validate Date Format using datetime module
    while True:
        date_str = input("Enter Scheduled Date (DD/MM/YYYY): ").strip()
        try:
            valid_date = datetime.strptime(date_str, "%d/%m/%Y")
            break
        except ValueError:
            print("Error: Invalid date format. Please strictly use DD/MM/YYYY.")
    
    # Save the new post to the file
    with open(POSTS_FILE, "a") as f:
        f.write(f"{pid}|{plat}|{cap}|{date_str}|Draft\n")
    print("Post added successfully.\nStatus: Draft")
    input("\nPress Enter to return to main menu...")

def update_status():
    """Option 2: Allows users to update a Draft to Scheduled, or Scheduled to Posted."""
    clear_screen()
    print("\nOption 2: Update Status")
    posts = load_posts()
    
    if not posts:
        print("No posts available.")
        input("\nPress Enter to return to main menu...")
        return

    print("Available Posts")
    for p in posts:
        print(f"{p['id']} - {p['status']}")
    
    pid = input("\nEnter Post ID: ").strip()
    for p in posts:
        if p['id'] == pid:
            print(f"Current Status: {p['status']}")
            print("1. Scheduled\n2. Posted")
            choice = input("Choose new status (1 or 2): ")
            if choice == "1":
                p['status'] = "Scheduled"
            elif choice == "2":
                p['status'] = "Posted"
            else:
                print("Invalid choice. Status not updated.")
                input("\nPress Enter to return to main menu...")
                return
                
            save_posts(posts)
            print("Status updated successfully.")
            input("\nPress Enter to return to main menu...")
            return
            
    print("Error: Post ID not found.")
    input("\nPress Enter to return to main menu...")

def record_engagement():
    """Option 3: Logs engagement metrics with validation ensuring the post is 'Posted' and inputs are integers."""
    clear_screen()
    print("\nOption 3: Record Engagement")
    pid = input("Enter Post ID: ").strip()
    
    posts = load_posts()
    post = next((p for p in posts if p['id'] == pid), None)
    
    # Validate post exists and status is appropriate for recording metrics
    if post and post['status'] == "Posted":
        # Using our robust get_valid_integer function
        likes = get_valid_integer("Likes: ")
        comments = get_valid_integer("Comments: ")
        shares = get_valid_integer("Shares: ")
        views = get_valid_integer("Views: ")
        
        with open(ENGAGEMENT_FILE, "a") as f:
            f.write(f"{pid}|{likes}|{comments}|{shares}|{views}\n")
        print("Engagement recorded successfully.")
    else:
        print("Error: Post not found or not yet 'Posted'. You can only record engagement for published posts.")
    
    input("\nPress Enter to return to main menu...")

def display_calendar():
    """Option 4: Displays all posts in a formatted table view."""
    clear_screen()
    posts = load_posts()
    print("\n=========================================================")
    print(f"{'POST ID':<10}{'DATE':<13}{'PLATFORM':<14}{'STATUS'}")
    print("=========================================================")
    if not posts:
        print("No posts found in the calendar.")
    else:
        for p in posts:
            print(f"{p['id']:<10}{p['date']:<13}{p['plat']:<14}{p['status']}")
    print("=========================================================")
    input("\nPress Enter to return to main menu...")

def generate_report(export=False):
    """Option 5 & 6: Analyzes engagement and platform data to generate performance reports."""
    clear_screen()
    posts = load_posts()
    platform_data = load_platforms()
    
    report_text = "=====================================\n"
    report_text += "PERFORMANCE REPORT\n"
    report_text += "=====================================\n"
    
    # Check if there is any data at all
    if not posts:
        report_text += "No posts or engagement data available to generate a report.\n"
    else:
        # Dictionaries to track analytics
        engagements = {}
        platform_engagements = {} 
        
        # Read engagement data if it exists
        if os.path.exists(ENGAGEMENT_FILE):
            with open(ENGAGEMENT_FILE, "r") as f:
                for line in f:
                    parts = line.strip().split('|')
                    if len(parts) == 5:
                        pid = parts[0]
                        total_eng = sum(map(int, parts[1:])) 
                        engagements[pid] = total_eng
        
        # Process post counts and tie engagements to platforms
        platforms_count = {}
        for p in posts:
            plat = p['plat']
            platforms_count[plat] = platforms_count.get(plat, 0) + 1
            if p['id'] in engagements:
                platform_engagements[plat] = platform_engagements.get(plat, 0) + engagements[p['id']]
                
        # Calculate best metrics
        best_post_id = max(engagements, key=engagements.get) if engagements else None
        most_interactive_plat = max(platform_engagements, key=platform_engagements.get) if platform_engagements else None
        
        # Build the rest of the report string
        report_text += "Total Posts Per Platform\n"
        for k, v in platforms_count.items(): 
            report_text += f"{k} : {v} post(s)\n"
            
        report_text += "\nBest Performing Post\n"
        if best_post_id:
            best_post_plat = next((p['plat'] for p in posts if p['id'] == best_post_id), "Unknown")
            best_eng = engagements[best_post_id]
            report_text += f"Post ID : {best_post_id}\n"
            report_text += f"Platform: {best_post_plat}\n"
            report_text += f"Total Engagement: {best_eng}\n"
            
            followers = platform_data.get(best_post_plat.lower())
            if followers and followers > 0:
                rate = (best_eng / followers) * 100
                report_text += f"Engagement Rate : {rate:.2f}% (Based on {followers} followers)\n"
        else:
            report_text += "No engagement data recorded yet.\n"
            
        report_text += f"\nMost Interactive Platform\n"
        if most_interactive_plat:
            report_text += f"{most_interactive_plat}\n"
        else:
            report_text += "No engagement data recorded yet.\n"
        
    # Handle Display vs Export
    if export:
        with open("report.txt", "w") as f:
            f.write(report_text)
        print(f"Report successfully exported to report.txt.")
    else:
        print(report_text)
        
    input("\nPress Enter to return to main menu...")

# ==========================================
# MAIN EXECUTION LOOP
# ==========================================
def main():
    """Main function that handles the core loop and user interface menu."""
    initialize_platforms() # Ensure platforms.txt exists on startup
    
    while True:
        clear_screen()
        print("=====================================")
        print("     SOCIAL MEDIA CONTENT PLANNER    ")
        print("=====================================")
        print("1. Add New Post")
        print("2. Update Post Status")
        print("3. Record Engagement Metrics")
        print("4. Display Content Calendar")
        print("5. Generate Performance Report")
        print("6. Export Report to File")
        print("7. Exit")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == '1': add_post()
        elif choice == '2': update_status()
        elif choice == '3': record_engagement()
        elif choice == '4': display_calendar()
        elif choice == '5': generate_report(export=False)
        elif choice == '6': generate_report(export=True)
        elif choice == '7': 
            clear_screen()
            print("Exiting Social Media Content Planner. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")
            input("\nPress Enter to try again...")

if __name__ == "__main__":
    main()