# This files contains your custom actions which can be used to run
# custom Python code.
#
# See this guide on how to implement these action:
# https://rasa.com/docs/rasa/custom-actions


# This is a simple example for a custom action which utters "Hello World!"

from typing import Any, Text, Dict, List
#
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import random
from db_connection import create_connection
#
#


class ActionHelloWorld(Action):

    def name(self) -> Text:
        return "action_greet"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        replies = [
            "Hello World!",
            "Hi there!",
            "Greetings!",
            "Hey!",
            "Howdy!",
            "What's up?",
            "Yo!",
            "Hiya!",
            "Good to see you!",
            "Hey there!",
            "Hello!",
            "Hi!"
            ]

        dispatcher.utter_message(text=random.choice(replies))

        return []

class ActionGoodBye(Action):

    def name(self) -> Text:
        return "action_goodbye"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        replies = ["Goodbye!",
                   "See you later!",
                   "Take care!",
                   "Farewell!",
                   "Bye!",
                   "Catch you later!",
                   "See ya!",
                   "Later!",
                   "Peace out!",
                   "I'm off!"]

        dispatcher.utter_message(text=random.choice(replies))

        return []
    

    
class ActionAskHours(Action):

    def name(self) -> Text:
        return "action_ask_hours"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        replies = ["We are open Monday to Friday, from 9 AM to 6 PM.",
                   "Our working hours are 9 AM to 6 PM, Monday to Friday.",
                   "You can visit us between 9 AM and 6 PM on weekdays.", "We operate from 9 in the morning till 6 in the evening, Monday through Friday."]

        dispatcher.utter_message(text=random.choice(replies))

        return []

class ActionAskLocation(Action):

    def name(self) -> Text:
        return "action_ask_location"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        replies = ["Our office is in Pune, near Pimpri Chowk.", 
                   "You can find us in Pune, close to Pimpri Chowk.",
                   "We are located in Pune, near the Pimpri Chowk area.",
                   "Our location is in Pune, just by Pimpri Chowk."]

        dispatcher.utter_message(text=random.choice(replies))

        return []

class ActionAskContact(Action):

    def name(self) -> Text:
        return "action_ask_contact"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        replies = ["You can contact us at 9876543210 "]
        dispatcher.utter_message(text=random.choice(replies))
        return []

class ActionAskMatchCricket(Action):

    def name(self) -> Text:
        return "action_match_cricket"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        replies = [
            "The next cricket match is on Saturday at 3 PM between Team A and Team B at the National Stadium.",
            "Team A will face Team B in the next cricket match on Saturday at 3 PM at the National Stadium.",
            "The upcoming cricket match is scheduled for Saturday at 3 PM, featuring Team A vs Team B at the National Stadium.",
            "You can watch the next cricket match between Team A and Team B on Saturday at 3 PM at the National Stadium."
            
        ]

        dispatcher.utter_message(text=random.choice(replies))

        return []
# for db queries:
class ActionFetch10Lead(Action):
    def name(self)->Text:
        return "action_get_last_n_leads"
   
    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
 
        limit = tracker.get_slot('limit')
 
        print(f"Fetching latest {limit} leads...")
        connection = create_connection()
 
        if connection:
            cursor = connection.cursor()
            try:
                query = f"SELECT name, email, phone FROM leads ORDER BY id DESC LIMIT {limit}"
                cursor.execute(query)
                results = cursor.fetchall()
 
                if results:
                    msg = "\n".join([f"👤 {r[0]} | ✉️ {r[1]} | 📞 {r[2]}" for r in results])
                    dispatcher.utter_message(text=f"Here are your last {limit} leads:\n{msg}")
                else:
                    dispatcher.utter_message(text="No leads found in the database.")
            except Exception as e:
                dispatcher.utter_message(text=f"Error: {e}")
            finally:
                cursor.close()
                connection.close()
        else:
            dispatcher.utter_message(text="Database connection error.")
 
        return []    

class ActionStoreLead(Action):
    def name(self) -> Text:
        return "action_store_lead"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        name = tracker.get_slot('name')
        email = tracker.get_slot('email')
        phone = tracker.get_slot('phone')
        print(f"Storing lead: {name}, {email}, {phone}")
        connection = create_connection()

        if connection:
            cursor = connection.cursor()
            try:
                query = "INSERT INTO leads (name, email, phone) VALUES (%s, %s, %s)"
                cursor.execute(query, (name, email, phone))
                connection.commit()
                dispatcher.utter_message(text="Lead information stored successfully.")
            except Exception as e:
                # dispatcher.utter_message(text=f"Error storing lead information: {e}")
                dispatcher.utter_message(text=f"Lead details were: Name: {name}, Email: {email}, Phone: {phone}")
            finally:
                cursor.close()
                connection.close()
        else:
            dispatcher.utter_message(text="Database connection error.")

        return []       

class ActionEditLeaddd(Action):
    def name(self):
        return "action_edit_lead"

    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: dict):
        email = tracker.get_slot("email")
        # name = tracker.get_slot("name")
        phone = tracker.get_slot("phone")

        # Validate email presence
        if not email:
            dispatcher.utter_message(text="Please provide the email of the lead you want to edit.")
            return []

        print(f"Editing lead: name={name}, email={email}, phone={phone}")
        

        try:
            connection = create_connection()
            cursor = connection.cursor()

            # ✅ FIXED: removed the extra comma before WHERE
            query = """
                UPDATE leads 
                SET phone = %s
                WHERE email = %s
            """
            cursor.execute(query, (name, phone, email))
            connection.commit()

            if cursor.rowcount > 0:
                dispatcher.utter_message(text=f"Lead details updated successfully for {email}.")
            else:
                dispatcher.utter_message(text=f"No lead found with email {email}.")

        except Exception as e:
            print(f"Error updating lead: {e}")
            dispatcher.utter_message(text="An error occurred while updating the lead.")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

        return []

            
class ActionEditLead(Action):
    def name(self):
        return "action_edit_lead"

    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: dict):
        email = tracker.get_slot("email")
        name = tracker.get_slot("name")
        phone = tracker.get_slot("phone")

        # Validate email presence
        if not email:
            dispatcher.utter_message(text="Please provide the email of the lead you want to edit.")
            return []

        print(f"Editing lead: name={name}, email={email}, phone={phone}")

        try:
            connection = create_connection()
            cursor = connection.cursor()

            update_fields = []
            update_values = []

            # Add only non-empty fields to update
            if name:
                update_fields.append("name = %s")
                update_values.append(name)
            if phone:
                update_fields.append("phone = %s")
                update_values.append(phone)

            # If no fields to update
            if not update_fields:
                dispatcher.utter_message(text="No fields provided to update.")
                return []

            # Final query assembly
            query = f"""
                UPDATE leads
                SET {', '.join(update_fields)}
                WHERE email = %s
            """

            # Append email at the end
            update_values.append(email)

            cursor.execute(query, update_values)
            connection.commit()

            if cursor.rowcount > 0:
                dispatcher.utter_message(text=f"Lead details updated successfully for {email}.")
            else:
                dispatcher.utter_message(text=f"No lead found with email {email}.")

        except Exception as e:
            print(f"Error updating lead: {e}")
            dispatcher.utter_message(text="An error occurred while updating the lead.")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

        return []
            