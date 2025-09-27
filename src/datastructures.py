
"""
update this file to implement the following already declared methods:
- add_member: Should add a member to the self._members list
- delete_member: Should delete a member from the self._members list
- update_member: Should update a member from the self._members list
- get_member: Should return a member from the self._members list
"""
from random import randint
from typing import Dict, List, Optional

class FamilyStructure:
    def __init__(self, last_name):
        self.last_name = last_name

        # example list of members
        self._members: List[Dict] = [
            
            {
                "id" : 1,
                "name": "John",
                "last_name": last_name,
                "age": 33,
                "lucky_numbers": [7, 13, 22]
            },
            {
                "id": 2,
                "name": "Jane",
                "last_name": last_name,
                "age": 35,
                "lucky_numbers": [10, 14, 3]
            },
            {
                "id": 3,
                "name": "Jimmy",
                "last_name": last_name,
                "age": 5,
                "lucky_numbers": [1]
            },
        ]

    # read-only: Use this method to generate random members ID's when adding members into the list
    def _generateId(self):
        return randint(0, 99999999)

    def add_member(self, member):
        # fill this method and update the return
        m = dict(member or {})
        if "id" not in m or m["id"] is None:
            m["id"]= self._generateId()

        m["last_name"]= self.last_name

        self._members.append(m)
        return m

    def delete_member(self, id):
        # fill this method and update the return
        for i, m in enumerate(self._members):
            if m.get("id") == id:
                self._members.pop(i)
                return True
        return False

    def get_member(self, id):
        # fill this method and update the return
        return next((m for m in self._members if m.get("id") == id), None)
        

    # this method is done, it returns a list with all the family members
    def get_all_members(self):
        return self._members
