def compute_metrics(sim):

    total = sim.total_accesses

    dram = sim.dram_hits

    cxl = sim.cxl_hits

    hit_rate = (dram / total) * 100

    avg_latency = (
        (dram * 100)
        +
        (cxl * 220)
    ) / total

    cold_pages = 0

    for p in sim.pages.values():

        if p.heat < 1:

            cold_pages += 1

    cold_ratio = (
        cold_pages / len(sim.pages)
    ) * 100

    temporal_locality = round(
        dram / total,
        2
    )

    spatial_locality = round(
        1 - (cxl / total),
        2
    )

    return {

        "Total Accesses": total,

        "Unique Pages": len(sim.pages),

        "DRAM Hits": dram,

        "CXL Hits": cxl,

        "Hit Rate": round(hit_rate, 2),

        "Average Latency": round(avg_latency, 2),

        "Cold Memory Ratio": round(cold_ratio, 2),

        "Promotions": sim.migration.promotions,

        "Demotions": sim.migration.demotions,

        "Temporal Locality": temporal_locality,

        "Spatial Locality": spatial_locality
    }