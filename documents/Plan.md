# Experiments
Four experiments, in priority order.

Student:  Small VLM--run on single home GPU
Teacher: Large VLM--multi-GPU (rented)

1. Zero-shot baselines. Run the student and teacher (and the optional API model) on the
test set with a fixed prompt and schema. This shows how far off-the-shelf models get
on OCT.
2. Learning curve. Fine-tune the student with LoRA on 50, 200, 1,000, and all training
scans, with true labels. Train the CNN on the same subsets. This produces the
headline chart. Run 3 seeds at the two smallest sizes, where results vary most.
3. Distillation. Have the teacher label the training scans once and save its outputs. At
each training size, compare a student trained on true labels with one trained on the
teacher's labels. Then test the scarce-label case: a few true labels plus teacher labels
on many unlabeled Kermany scans.
4. One ablation. LoRA on the language layers only, versus language layers plus the vision
side. This tells you whether OCT needs the image encoder adapted, which is a
question a lab reader will find interesting.
