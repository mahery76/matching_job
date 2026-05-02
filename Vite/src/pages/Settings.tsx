import { motion } from "motion/react";

export default function Settings() {
  return (
    <motion.div
      initial={{ opacity: 0, x: -20 }}
      animate={{ opacity: 1, x: 0 }}
      transition={{ duration: 0.5 }}
      id="settings-page"
    >
      <h1 className="text-3xl font-bold text-gray-900 mb-6" id="settings-title">Settings</h1>
      
      <div className="bg-white rounded-2xl border border-gray-200 overflow-hidden" id="settings-form">
        <div className="p-8 space-y-6">
          <div className="space-y-2">
            <label className="text-sm font-medium text-gray-700">App Name</label>
            <input 
              type="text" 
              defaultValue="My Minimal App" 
              className="w-full px-4 py-2 bg-gray-50 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:outline-none transition-shadow"
              id="input-app-name"
            />
          </div>
          <div className="space-y-2">
            <label className="text-sm font-medium text-gray-700">Notifications</label>
            <div className="flex items-center gap-3">
              <input type="checkbox" defaultChecked className="w-4 h-4 text-blue-600 rounded" id="checkbox-notifications" />
              <span className="text-gray-600">Enable email updates</span>
            </div>
          </div>
          <button className="bg-blue-600 text-white px-6 py-2 rounded-lg font-medium hover:bg-blue-700 transition-colors" id="btn-save-settings">
            Save Changes
          </button>
        </div>
      </div>
    </motion.div>
  );
}
