import sys
import urllib.request
import json
import urllib.error

def fetch_github_activity(username):
    url = f"https://api.github.com/users/{username}/events"
    
    try:
        with urllib.request.urlopen(url) as response:
            if response.getcode() == 200:
                data = json.loads(response.read().decode())
                display_activity(data)
            else:
                print(f"Error: Terjadi masalah dengan status code {response.getcode()}")
                
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"Error: Username '{username}' tidak ditemukan.")
        elif e.code == 403:
            print("Error: API rate limit tercapai. Silakan coba lagi nanti.")
        else:
            print(f"Error HTTP: {e.code}")
    except urllib.error.URLError as e:
        print(f"Error Koneksi: {e.reason}")

def display_activity(events):
    if not events:
        print("Tidak ada aktivitas terbaru untuk user ini.")
        return

    print("Output:")
    for event in events:
        event_type = event.get('type')
        repo_name = event.get('repo', {}).get('name')
        
        if event_type == "PushEvent":
            commit_count = event.get('payload', {}).get('size', 0)
            print(f"- Pushed {commit_count} commits to {repo_name}")
        elif event_type == "IssuesEvent":
            action = event.get('payload', {}).get('action')
            print(f"- {action.capitalize()} a new issue in {repo_name}")
        elif event_type == "WatchEvent":
            print(f"- Starred {repo_name}")
        elif event_type == "CreateEvent":
            ref_type = event.get('payload', {}).get('ref_type')
            print(f"- Created a new {ref_type} in {repo_name}")
        else:
            print(f"- {event_type.replace('Event', '')} in {repo_name}")

def main():
    if len(sys.argv) < 2:
        print("Penggunaan: python github_activity.py <username>")
        return
    
    username = sys.argv[1]
    fetch_github_activity(username)

if __name__ == "__main__":
    main()