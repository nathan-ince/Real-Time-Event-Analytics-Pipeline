import json
import random
import sys
import time

from pathlib import Path
from threading import Lock, Thread
from typing import NamedTuple, TextIO

from helpers.utils.generate_current_timestamp import generate_current_timestamp
from helpers.utils.generate_random_uuid import generate_random_uuid

from pipeline.enums.log_level import LogLevel
from pipeline.models.system import System
from pipeline.utils.get_systems import get_systems

from dev.v2.models.product import Product
from dev.v2.utils.load_products import load_products, ProductCatalogPath
from dev.v2.large import RequestVariant, ResponseVariant, choose_request, choose_response


SHOW_THROUGHPUT = True
BATCH_SIZE = 2000


SYSTEMS_JSON_FILE_PATH = Path("src/pipeline/config/systems.json")


def load_systems() -> list[System]:
    print("Loading Systems → ", end="")
    result = get_systems(path := SYSTEMS_JSON_FILE_PATH)

    if result["success"] is False:
        print("Failure")
        sys.exit(1)

    print("Success\n")
    return result["systems"]


class SystemState:
    def __init__(self, is_active=False):
        self.is_active = is_active


def build_request_section(system: System, request: RequestVariant, address=None):

    return {
        "timestamp": generate_current_timestamp(),
        "title": request.title,
        "address": address if address else request.address,
        "method": request.method.value,
        "ip": system["ip"],
        "country": system["country"],
        "region": system["region"],
        "cookies": None,
        "headers": {"user-agent": [system["user_agent"]]},
        "parameters": None,
    }


def build_response_section(response: ResponseVariant):

    return {
        "timestamp": generate_current_timestamp(),
        "title": response.title,
        "status": response.status,
        "cookies": None,
        "headers": None,
    }


def get_log_level_from_status(status: int):

    f = status // 100

    if f <= 3:
        return LogLevel.INFO

    if f == 4:
        return LogLevel.WARNING

    if f == 5:
        return LogLevel.ERROR

    return LogLevel.DEBUG


def build_http_event(system, request, response, address=None):

    request_section = build_request_section(system, request, address)
    response_section = build_response_section(response)

    http = {
        "latency": random.randint(20, 500),
        "request": request_section,
        "response": response_section,
    }

    return {
        "timestamp": generate_current_timestamp(),
        "version": 1,
        "message": "generated log",
        "level": get_log_level_from_status(response.status).value,
        "tags": ["http"],
        "request_id": str(generate_random_uuid()),
        "session_id": None,
        "account_id": None,
        "http": http,
    }


class Inventory(NamedTuple):

    hats: list[Product]
    pants: list[Product]
    shirts: list[Product]
    shoes: list[Product]
    shorts: list[Product]
    socks: list[Product]
    underwear: list[Product]


class Popularity(NamedTuple):

    hats: list[float]
    pants: list[float]
    shirts: list[float]
    shoes: list[float]
    shorts: list[float]
    socks: list[float]
    underwear: list[float]


class GenConfig(NamedTuple):

    systems: list[System]
    dynamics: dict[str, SystemState]
    inventory: Inventory
    popularity: Popularity
    file_handle: TextIO
    file_lock: Lock


records = 0
records_lock = Lock()


def increment(n):

    global records

    with records_lock:
        records += n


def resolve_address(config, request):

    address = request.address

    match request:

        case RequestVariant.ViewSpecificHat:
            address = request.address.format(
                id=random.choice(config.inventory.hats).id
            )

        case RequestVariant.ViewSpecificPants:
            address = request.address.format(
                id=random.choice(config.inventory.pants).id
            )

        case RequestVariant.ViewSpecificShirt:
            address = request.address.format(
                id=random.choice(config.inventory.shirts).id
            )

        case RequestVariant.ViewSpecificShoes:
            address = request.address.format(
                id=random.choice(config.inventory.shoes).id
            )

        case RequestVariant.ViewSpecificShorts:
            address = request.address.format(
                id=random.choice(config.inventory.shorts).id
            )

        case RequestVariant.ViewSpecificSocks:
            address = request.address.format(
                id=random.choice(config.inventory.socks).id
            )

        case RequestVariant.ViewSpecificUnderwear:
            address = request.address.format(
                id=random.choice(config.inventory.underwear).id
            )

    return address


def start_async_generation_loop(config: GenConfig, system: System):

    request = RequestVariant.ViewHomePage

    while config.dynamics[system["ip"]].is_active:

        lines = []

        for _ in range(BATCH_SIZE):

            response = choose_response(request)

            address = resolve_address(config, request)

            log = build_http_event(system, request, response, address)

            lines.append(json.dumps(log) + "\n")

            request = choose_request(response)

        with config.file_lock:

            config.file_handle.writelines(lines)

        increment(len(lines))


def enable_system(config, system):

    config.dynamics[system["ip"]].is_active = True

    Thread(
        target=start_async_generation_loop,
        args=(config, system),
        daemon=True,
    ).start()


def monitor():

    if not SHOW_THROUGHPUT:
        return

    last = 0

    while True:

        time.sleep(1)

        with records_lock:
            current = records

        print(f"records/sec = {current - last:,} | total = {current:,}")

        last = current


def main():

    systems = load_systems()

    inventory = Inventory(
        hats=load_products(ProductCatalogPath.HATS),
        pants=load_products(ProductCatalogPath.PANTS),
        shirts=load_products(ProductCatalogPath.SHIRTS),
        shoes=load_products(ProductCatalogPath.SHOES),
        shorts=load_products(ProductCatalogPath.SHORTS),
        socks=load_products(ProductCatalogPath.SOCKS),
        underwear=load_products(ProductCatalogPath.UNDERWEAR),
    )

    popularity = Popularity(
        hats=[],
        pants=[],
        shirts=[],
        shoes=[],
        shorts=[],
        socks=[],
        underwear=[],
    )

    path = Path("data/v2.json")

    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "a", buffering=1024 * 1024) as f:

        config = GenConfig(
            systems=systems,
            dynamics={s["ip"]: SystemState() for s in systems},
            inventory=inventory,
            popularity=popularity,
            file_handle=f,
            file_lock=Lock(),
        )

        Thread(target=monitor, daemon=True).start()

        for system in systems:
            enable_system(config, system)

        input("press enter to stop\n")

        for s in config.dynamics.values():
            s.is_active = False


if __name__ == "__main__":
    main()