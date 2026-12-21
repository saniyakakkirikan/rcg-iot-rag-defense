
# rcg-iot-rag-defense

## Note on row_id in the demo outputs

In `results/pipeline_demo*/pipeline_demo_examples.json`, `row_id` is copied from the predictions CSV. For Edge-IIoTset it comes from `row_in_sample`. For CICIoT2023 it comes from `row_in_deduped_sample`, so it points into the deduplicated sample, not the raw test set.