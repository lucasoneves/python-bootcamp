class User:
    def __init__(self, id: str, username: str):
        self.id = id
        self.username = username
        self.followers = 0
        self.following = 0

    def follow(self, user):
        user.followers += 1
        self.following += 1


user_list: list[User] = []

def create_user(slug, id, username):
    slug = User(id, username)
    user_list.append(slug)
    
create_user("user1", "d736eb0a-4393-47ab-8caa-226acf613dab", "Lucas Neves")
create_user("user2", "229ddd36-7239-4d79-b93b-2ac22cb48db8", "Larissa Pardini")
create_user("user1", "90f58e94-eb9e-482c-a572-9271664d6294", "Natália Prétola")

print(user_list)

def show_user(data) -> None:
    for item in data:
        print(
            {
                "username": item.username,
                "id": item.id,
                "followers": item.followers,
                "following": item.following,
            }
        )


show_user(user_list)
