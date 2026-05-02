import { motion } from "motion/react";

export default function Home() {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
      id="home-page"
    >
      <h1 className="text-3xl font-bold text-gray-900 mb-4" id="home-title">Welcome Home</h1>
      <p className="text-lg text-gray-600 leading-relaxed max-w-2xl" id="home-desc">
        This is a minimal React layout with a toggleable sidebar. It's built with 
        Tailwind CSS, React Router, and Lucide icons. Feel free to explore the 
        links on the sidebar.
      </p>

      <div className="mt-12 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6" id="home-grid">
        {[1, 2, 3].map((i) => (
          <div key={i} className="bg-white p-6 rounded-2xl border shadow-sm" id={`card-${i}`}>
            <div className="w-10 h-10 bg-blue-100 rounded-lg flex items-center justify-center text-blue-600 mb-4">
              <span className="font-bold">{i}</span>
            </div>
            <h3 className="font-semibold text-lg mb-2">Feature {i}</h3>
            <p className="text-gray-500 text-sm">
              Discover how easy it is to customize this layout for your own needs. 
              Built for speed and performance.
            </p>
          </div>
        ))}
      </div>
    </motion.div>
  );
}
