
USERS_DB = []
POSTS_DB = []
NEXT_USER_ID = 1001
NEXT_POST_ID = 5001
CURRENT_USER_ID = None 



def create_user(username, bio="No bio yet"):
    """Creates a new user and adds them to the USERS_DB."""
    global NEXT_USER_ID
    
    
    for user in USERS_DB:
        if user['username'].lower() == username.lower():
            print(f"❌ Error: Username '{username}' already exists. Try again.")
            return None

    new_user = {
        'user_id': NEXT_USER_ID,
        'username': username,
        'bio': bio,
        'connections': [], 
    }
    USERS_DB.append(new_user)
    print(f"✅ User '{username}' created successfully with ID: {NEXT_USER_ID}")
    NEXT_USER_ID += 1
    return new_user

def get_user_by_id(user_id):
    """Utility function to find a user dictionary by ID."""
    try:
        user_id = int(user_id)
    except ValueError:
        return None
        
    for user in USERS_DB:
        if user['user_id'] == user_id:
            return user
    return None

def display_user_profile(user_id):
    """Displays the profile details of a given user."""
    user = get_user_by_id(user_id)
    if not user:
        print(f"❌ Error: User with ID {user_id} not found.")
        return

    print("\n--- 👤 USER PROFILE ---")
    print(f"ID: {user['user_id']}")
    print(f"Username: {user['username']}")
    print(f"Bio: {user['bio']}")
    
    
    connected_names = [get_user_by_id(uid)['username'] for uid in user['connections'] if get_user_by_id(uid)]
    print(f"Connections ({len(connected_names)}): {', '.join(connected_names) if connected_names else 'None'}")
    print("------------------------\n")

def login_user(user_id):
    """Sets the current user for interactive actions."""
    global CURRENT_USER_ID
    user = get_user_by_id(user_id)
    if user:
        CURRENT_USER_ID = user['user_id']
        print(f"\n🔑 Logged in as: *{user['username']}* (ID: {user['user_id']})\n")
        return True
    else:
        print(f"❌ Login failed. User ID {user_id} not found.")
        return False




def create_post(author_id, content):
    """Creates a new post and adds it to the POSTS_DB."""
    global NEXT_POST_ID
    if not get_user_by_id(author_id):
        print(f"❌ Error: Cannot create post. Author ID {author_id} not found.")
        return None
        
    new_post = {
        'post_id': NEXT_POST_ID,
        'author_id': author_id,
        'content': content,
        'likes': [],    
        'comments': [], 
    }
    POSTS_DB.append(new_post)
    print(f"✅ Post created by {get_user_by_id(author_id)['username']} (ID: {NEXT_POST_ID})")
    NEXT_POST_ID += 1
    return new_post

def get_post_by_id(post_id):
    """Utility function to find a post dictionary by ID."""
    try:
        post_id = int(post_id)
    except ValueError:
        return None
        
    for post in POSTS_DB:
        if post['post_id'] == post_id:
            return post
    return None

def display_post(post):
    """Displays a single post in a readable format."""
    author = get_user_by_id(post['author_id'])
    author_name = author['username'] if author else "Unknown User"
    
    print(f"\n--- 📝 POST ID: {post['post_id']} ---")
    print(f"AUTHOR: {author_name}")
    print(f"CONTENT: {post['content']}")
    print(f"👍 Likes: {len(post['likes'])}")
    print(f"💬 Comments ({len(post['comments'])}):")
    
    
    if post['comments']:
        for comment in post['comments']:
            commenter = get_user_by_id(comment['user_id'])
            commenter_name = commenter['username'] if commenter else "Unknown User"
            print(f"   > {commenter_name}: {comment['text']}")
    else:
        print("   (No comments yet)")
    print("--------------------------")

def display_all_posts():
    """Displays all posts in the database."""
    print("\n\n=============== GLOBAL FEED ===============")
    if not POSTS_DB:
        print("The feed is empty. Be the first to post!")
    for post in reversed(POSTS_DB):
        display_post(post)
    print("=========================================\n")




def like_post(user_id, post_id):
    """Adds a user's like to a post."""
    post = get_post_by_id(post_id)
    user = get_user_by_id(user_id)
    
    if not post or not user:
        print("❌ Error: Post or User not found.")
        return

    if user_id in post['likes']:
        post['likes'].remove(user_id)
        print(f"👎 {user['username']} unliked Post {post_id}.")
        return

    post['likes'].append(user_id)
    print(f"👍 {user['username']} liked Post {post_id}!")

def add_comment(user_id, post_id, text):
    """Adds a comment to a post."""
    post = get_post_by_id(post_id)
    user = get_user_by_id(user_id)
    
    if not post or not user:
        print("❌ Error: Post or User not found.")
        return

    new_comment = {
        'user_id': user_id,
        'text': text
    }
    post['comments'].append(new_comment)
    print(f"💬 {user['username']} commented on Post {post_id}.")

def connect_users(user1_id, user2_id):
    """Establishes a connection between two users (user1 follows user2)."""
    try:
        user1_id = int(user1_id)
        user2_id = int(user2_id)
    except (TypeError, ValueError):
        print("❌ Error: Invalid User ID(s).")
        return

    user1 = get_user_by_id(user1_id)
    user2 = get_user_by_id(user2_id)
    
    if not user1 or not user2:
        print("❌ Error: One or both users not found for connection.")
        return
        
    if user1_id == user2_id:
        print("❌ Error: Cannot connect to yourself.")
        return

    if user2_id in user1['connections']:
        print(f"⚠️ Warning: {user1['username']} is already connected to {user2['username']}.")
        return
        
    user1['connections'].append(user2_id)
    print(f"🔗 {user1['username']} is now connected to {user2['username']}!")


def filter_posts_by_author(author_id):
    """Filters and displays posts written by a specific author."""
    author = get_user_by_id(author_id)
    if not author:
        print(f"❌ Error: Author ID {author_id} not found.")
        return
        
    filtered_posts = [post for post in POSTS_DB if post['author_id'] == author_id]
    
    print(f"\n\n=============== POSTS BY {author['username'].upper()} ===============")
    if not filtered_posts:
        print(f"{author['username']} hasn't posted anything yet.")
    for post in reversed(filtered_posts):
        display_post(post)
    print("==================================================\n")

def main_menu():
    """The main interactive loop for the social media platform."""
    print("Welcome to the Simple Social Media Platform!")
    create_user("Alice", "Initial coder")
    create_user("Bob", "Loves to connect")
    create_user("Charlie", "Ready to post")
    login_user(1001)

    while True:
        current_user = get_user_by_id(CURRENT_USER_ID)
        username = current_user['username'] if current_user else "GUEST"
        
        print(f"\n--- Current User: *{username}* (ID: {CURRENT_USER_ID}) ---")
        print("\n*SELECT AN ACTION*")
        print("1. Create New User")
        print("2. Login/Switch User")
        print("3. View Global Feed (All Posts)")
        print("4. Create Post")
        print("5. Interact (Like/Comment/Connect)")
        print("6. View My Profile")
        print("7. Filter Posts by Author")
        print("0. Exit")
        
        choice = input("Enter choice (0-7): ").strip()
        if choice == '1':
            new_user = input("Enter new username: ").strip()
            bio = input("Enter a short bio (optional): ").strip()
            create_user(new_user, bio)
        
        elif choice == '2':
            user_id = input("Enter User ID to log in: ").strip()
            login_user(user_id)
            
        elif choice == '0':
            print("👋 Thank you for using the platform. Goodbye!")
            break

        elif CURRENT_USER_ID is None and choice not in ['1', '2', '0']:
            print("⚠️ Please log in first (Option 2) before performing this action.")
            continue
            
        elif choice == '3':
            display_all_posts()
        
        elif choice == '4':
            content = input("Enter your post content: ").strip()
            if content:
                create_post(CURRENT_USER_ID, content)
            else:
                print("❌ Post content cannot be empty.")
                
        elif choice == '5':
            print("\n*INTERACTION MENU*")
            print("5a. Like/Unlike a Post")
            print("5b. Add a Comment")
            print("5c. Connect to another User")
            
            sub_choice = input("Enter sub-choice (5a/5b/5c): ").lower().strip()
            
            if sub_choice == '5a':
                post_id = input("Enter Post ID to like/unlike: ").strip()
                like_post(CURRENT_USER_ID, post_id)
            elif sub_choice == '5b':
                post_id = input("Enter Post ID to comment on: ").strip()
                comment_text = input("Enter your comment: ").strip()
                if comment_text:
                    add_comment(CURRENT_USER_ID, post_id, comment_text)
                else:
                    print("❌ Comment cannot be empty.")
            elif sub_choice == '5c':
                target_id = input("Enter User ID to connect with: ").strip()
                connect_users(CURRENT_USER_ID, target_id)
            else:
                print("❌ Invalid sub-choice.")
                
        elif choice == '6':
            display_user_profile(CURRENT_USER_ID)
            
        elif choice == '7':
            target_id = input("Enter User ID whose posts you want to see: ").strip()
            filter_posts_by_author(target_id)
            
        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main_menu()