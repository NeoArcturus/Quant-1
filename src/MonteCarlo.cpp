#include <cmath>
#include <algorithm>
#include <random>
#include <vector>
#include <thread>

void worker_task(double S0, double K, double r, double sigma, double T,
                 int num_sims, double &partial_payoff_sum)
{

    std::random_device rd;
    std::mt19937 gen(rd());
    std::normal_distribution<> d(0.0, 1.0);

    double drift = (r - 0.5 * sigma * sigma) * T;
    double vol_sqrt = sigma * std::sqrt(T);
    double local_sum = 0.0;

    for (int i = 0; i < num_sims; ++i)
    {
        double Z = d(gen);

        double ST = S0 * std::exp(drift + vol_sqrt * Z);
        double payoff = std::max(ST - K, 0.0);

        local_sum += payoff;
    }

    partial_payoff_sum = local_sum;
}

extern "C"
{
    double price_european_call(double S0, double K, double r, double sigma, double T, int num_sims)
    {
        unsigned int num_threads = std::thread::hardware_concurrency();

        if (num_threads == 0)
            num_threads = 4;

        std::vector<std::thread> threads;
        std::vector<double> partial_sums(num_threads, 0.0);
        int sims_per_thread = num_sims / num_threads;

        for (unsigned int i = 0; i < num_threads; ++i)
        {
            int count = (i == (num_threads - 1))
                            ? (num_sims - i * sims_per_thread)
                            : sims_per_thread;

            threads.emplace_back(worker_task, S0, K, r, sigma, T, count, std::ref(partial_sums[i]));
        }

        for (auto &thread : threads)
            thread.join();

        double total_sum = 0.0;
        for (double s : partial_sums)
            total_sum += s;

        double avg_payoff = total_sum / static_cast<double>(num_sims);

        return std::exp(-r * T) * avg_payoff;
    }
}