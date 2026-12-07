# Play the trained pick-and-place policy included in ~/dofbot_rl/train_result.
# To play your own run instead, point CHECKPOINT_PATH at
# ~/IsaacLab/logs/rsl_rl/dofbot_v2_pick_place/<run>_pick_place/<model>.pt
cd ~/dofbot_rl
CHECKPOINT_PATH="$HOME/dofbot_rl/train_result/pick_place/model_4997.pt" \
  bash cmd/play_pick_place.sh
