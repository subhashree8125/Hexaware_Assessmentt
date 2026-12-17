def main():
    parcel_hub = {
        "PKG1001": "CHN",
        "PKG1002": "BLR",
        "PKG1003": "MUM",
        "PKG1004": "CHN",
        "PKG1005": "HYD",
        "PKG1006": "CBE",
        "PKG1007": "BLR"
    }

    scanned_hubs = {}
    scans = [
        ("PKG1001", "CHN"),
        ("PKG1002", "BLR"),
        ("PKG1003", "MUM"),
        ("PKG1001", "CHN"),
        ("PKG1004", "CHN"),
        ("PKG1002", "BLR")
    ]

    print("PARCEL TRACKING CHECK")
    for parcel, hub in scans:
        if parcel not in parcel_hub:
            print(parcel, "is not registered")
            continue

        if parcel not in scanned_hubs:
            scanned_hubs[parcel] = []

        if hub in scanned_hubs[parcel]:
            print(parcel, "scanned twice at", hub)
        else:
            scanned_hubs[parcel].append(hub)
            print(parcel, "scan recorded at", hub)


if __name__ == "__main__":
    main()
