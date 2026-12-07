import math
from abc import ABC, abstractmethod
from flask import Flask, jsonify, request

app = Flask(__name__)


class BaseVehicle(ABC):
    def __init__(self, vehicle_type: str):
        self.vehicle_type = vehicle_type

    @abstractmethod
    def calculate_trip_cost(self, minutes: int, hour: int = 12) -> float:
        pass

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}(type={self.vehicle_type})>"


class KickScooter(BaseVehicle):
    START_PRICE = 50.0
    MINUTE_RATE = 7.0

    def calculate_trip_cost(self, minutes: int, hour: int = 12) -> float:
        return round(self.START_PRICE + (minutes * self.MINUTE_RATE), 2)


class RegularBike(BaseVehicle):
    INTERVAL_MINUTES = 30
    INTERVAL_PRICE = 100.0

    def calculate_trip_cost(self, minutes: int, hour: int = 12) -> float:
        intervals = max(1, math.ceil(minutes / self.INTERVAL_MINUTES))
        return round(intervals * self.INTERVAL_PRICE, 2)


class ElectricBike(BaseVehicle):
    DAY_RATE = 10.0
    NIGHT_RATE = 15.0

    def calculate_trip_cost(self, minutes: int, hour: int = 12) -> float:
        rate = self.NIGHT_RATE if (hour >= 23 or hour < 6) else self.DAY_RATE
        return round(minutes * rate, 2)


VEHICLE_REGISTRY = {
    "kick_scooter": KickScooter("kick_scooter"),
    "regular_bike": RegularBike("regular_bike"),
    "electric_bike": ElectricBike("electric_bike"),
}


@app.route("/api/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    if not data or "vehicle_type" not in data or "minutes" not in data:
        return jsonify({"error": "Не переданы обязательные параметры"}), 400

    v_type = data["vehicle_type"]
    minutes = int(data["minutes"])
    hour = int(data.get("hour", 12))

    vehicle = VEHICLE_REGISTRY.get(v_type)
    if not vehicle:
        return jsonify({"error": f"Неизвестный тип транспорта: {v_type}"}), 400

    cost = vehicle.calculate_trip_cost(minutes=minutes, hour=hour)
    return jsonify({
        "vehicle_type": v_type,
        "minutes": minutes,
        "cost": cost
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
