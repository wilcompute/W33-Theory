// Seven-center paired photon contrast selected from archived countermodels.
#define WORLDSHEET_LIBRARY
#include "worldsheet.cpp"
#undef WORLDSHEET_LIBRARY

using PairResult = array<double, 4>;

PairResult observe_design(HT &state, double q) {
    constexpr double lag = .95;
    constexpr double speed = 1.5;
    constexpr int centers = 7;
    double target = exp(-lag * speed);
    vector<pair<double, int>> times;
    for (int center = 0; center < centers; ++center) {
        double t = state.T / 2 + (center - 3) * .3 / q;
        for (int side = -1; side <= 1; ++side) {
            times.emplace_back(t + side * lag / q, 3 * center + side + 1);
        }
    }
    sort(times.begin(), times.end());
    assert(times.front().first > 0 && times.back().first < state.T);
    auto marks = state.collect();
    auto current = state.get_mode();
    array<Mode, 3 * centers> values{};
    size_t event = 0;
    for (auto [time, index] : times) {
        while (event < marks.size() && marks[event].t < time) {
            for (int channel = 0; channel < 6; ++channel) {
                current[channel] += state.change[marks[event].a][channel];
            }
            ++event;
        }
        values[index] = current;
    }
    PairResult result{};
    for (int center = 0; center < centers; ++center) {
        for (int channel = 0; channel < 6; ++channel) {
            auto left = values[3 * center][channel];
            auto mid = values[3 * center + 1][channel];
            auto right = values[3 * center + 2][channel];
            result[0] += real(conj(left - target * mid) * (right - target * mid));
            result[1] += norm(mid);
            result[2] += real(conj(left + right) * mid) / 2;
            result[3] += real(conj(left) * right);
        }
    }
    for (auto &value : result) value /= 6 * centers * q;
    result[0] /= (1 + target) * (1 + target);
    return result;
}

int main(int argc, char **argv) {
    if (argc != 7) {
        cerr << "L warm draws blocks Tq seed\n";
        return 1;
    }
    int side = atoi(argv[1]), warm = atoi(argv[2]), draws = atoi(argv[3]);
    int blocks = atoi(argv[4]);
    double scaled_time = atof(argv[5]);
    auto seed = stoull(argv[6]);
    assert(draws % blocks == 0);
    double q = 2 * sin(acos(-1.) / side);
    HT state(side, seed, scaled_time / q, .02, .22701767);
    state.initialize(seed % 2 == 0);
    for (int i = 0; i < warm; ++i) state.sweep();
    vector<PairResult> output(blocks);
    for (int i = 0; i < draws; ++i) {
        state.sweep();
        if (i % 100 == 0) state.validate();
        auto row = observe_design(state, q);
        auto &block = output[i / (draws / blocks)];
        for (int j = 0; j < 4; ++j) block[j] += row[j] / (draws / blocks);
    }
    cout << setprecision(12) << side << " " << seed << " " << state.T << " " << warm << " " << draws << "\n";
    for (auto block : output) {
        cout << "B";
        for (double value : block) cout << " " << value;
        cout << "\n";
    }
}
