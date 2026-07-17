from graph.state import ScrumState
import json
class jira_agent:

    def execute(self, state: ScrumState) -> ScrumState:

        print("\n============= Jira Agent =============")

        payload = []

        for epic in state["epics"]:

            payload.append({
                "issue_type": "Epic",
                "summary": epic["title"],
                "description": epic["description"]
            })

            for story in epic.get("stories",[]):

                payload.append(
                        {
                            "issue_type": "Story",
                            "summary": story["title"],
                            "description": story["description"],
                            "story_points": story["story_points"],
                            "dependencies": story["dependencies"],
                            "acceptance_criteria": story["acceptance_criteria"],
                            "parent": epic["title"]
                        }
                ) 

                for task in story.get("tasks", []):

                    payload.append({
                        "issue_type": "Task",
                        "summary": task["title"],
                        "description": task["description"],
                        "parent": story["title"]
                    })

        state["jira_payload"] = payload

        state["response"] = payload

        state["current_step"] = "end"

        print(f"Prepared {len(payload)} Jira issue(s).")
        print("\n========== JIRA PAYLOAD ==========")

        print(json.dumps(payload, indent=4))

        print("=====================================\n")

        return state


jira_agent = jira_agent()