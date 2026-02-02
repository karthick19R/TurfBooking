from turfbooking.models.turfslots import TurfSlots
class TurfSlotDomain:
    def checkavaiable(self,data:None|TurfSlots) -> bool:
        return data is None
    def bookslot(self,data:TurfSlots):
        return data
    def get_all_booked_slots(self,data):
        return data
    def updatestatus(self,data):
        return data
    def bookbulkslot(self, data):
        total_price = 0
        turf_id = data[0].turf_id
        user_id = data[0].user_id
        status = data[0].status
        slots = []
        for slot in data:
            total_price += slot.price
            slots.append({
                "slot_id": slot.id,
                "slot_time": slot.slot_time,
                "price": slot.price
            })
        return {
            "user_id": user_id,
            "turf_id": turf_id,
            "status": status,
            "total_price": total_price,
            "slots": slots
        }
